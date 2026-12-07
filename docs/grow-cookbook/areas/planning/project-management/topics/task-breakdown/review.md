# Review: task-breakdown

## Findings

none

## Checked

- Citations (criterion 2): all 30 named rules in `rules.md` end with exactly one `(claim: …)` or `(claims: …)` citation and nothing after it. Every cited id is a claim in research.json, and some verdict names each one. No rule cites a `-prior` claim.
- Coverage (criterion 2): every claim that a `supported` or `new` verdict names is cited by at least one rule. The only verdict-named claims left uncited are the three `-prior` claims. research.json has no claim that no verdict names.
- Strength (criterion 3): no rule carries MUST. Every rule is SHOULD, SHOULD NOT or MAY.
  - `defer-assignment-until-work-starts` cites `pre-assigning-undermines-self-management`, which the second check refuted. It is held at SHOULD, and the rationale says so.
  - `blocker-records-dates` is MAY, matching "some teams" (`blocker-note-records-dates`).
  - The MAY carve-out in `backlog-is-kept-ordered` rests on `linear-priority-optional`.
  - Tracker-convention claims such as `jira-flag-with-reason` and `github-blocked-icon` carry SHOULD, as `strength-follows-evidence` allows for a tool convention.
- Each rule follows from its claims:
  - Size: `task-sized-hours-to-a-few-days` takes "hours to a few days" and the week-or-more bound from the cited Spolsky, DORA and Scrum Guide claims.
  - Splitting: `split-into-vertical-slices` follows from Humanizing Work, SAFe and the WBS outcome claim.
  - Ownership: `started-task-has-one-owner` follows from Linear's single assignee, with GitHub's ten-assignee limit noted.
  - Milestones: `link-tasks-to-milestones` follows from the GitHub, NASA, Linear and Sprint Goal claims.
- Contradicted rules are replaced, not kept in their prior words (criterion 5):
  - `task-has-assignee-and-priority` is rewritten from its routed claims as `defer-assignment-until-work-starts`, `started-task-has-one-owner` and the priority-optional carve-out in `backlog-is-kept-ordered`.
  - `blocked-task-references-blocker` is rewritten at SHOULD from `github-define-blocked-by`, `jira-flag-with-reason` and `blocker-note-states-reason`, together with the merged `waiting-for-names-whom` and `trackers-record-blocked-by-links`. Neither replacement keeps the prior "MUST pass this check" text.
- Left out (criterion 5): `task-milestone-must-exist` (unsupported) is absent, and the rationale says it remains the team's own policy.
- Merges (criterion 5): renames.json and `rule_aliases` in artifact.json list the same five mappings.
  - `break-down-assign-and-prioritize-tasks` and `split-large-estimates` merge into `task-sized-hours-to-a-few-days`.
  - `task-has-assignee-and-priority` merges into `defer-assignment-until-work-starts`.
  - `blocker-states-reason` and `blocker-names-whom-or-what-it-waits-on` merge into `blocked-task-references-blocker`.
  - Each survivor is at SHOULD, the lowest strength among the rules it absorbed.
- No overlap is left unmerged. The remaining near neighbours each require a different practice:
  - `split-unestimable-tasks` (cannot be estimated) and `task-sized-hours-to-a-few-days` (too large).
  - The two WBS heuristics: 80 hours and one reporting period.
  - `tasks-specific-and-actionable`, `task-states-its-outcome`, `task-title-states-the-task` and `task-names-visible-action`.
  - The blocked-task rules: identify, mark, remove, note, link, dates and keep.
- Slots and splits: routing.md declares no slots and owner-list.md no real splits or open questions. The guideline has no `## Slots` part and settles no owner question. The lint WARN about undeclared slots therefore does not stand against the routing.
- Template conformance:
  - `cookr roles check` reports ok, 30 rules and no findings.
  - The parts are in the required order: intro, Rules, two how-tos, Examples, What a reviewer looks for, A complete review must establish, A build must establish, Rationale, References, Change History.
  - The build bar has exactly one line per named rule (30) and no line naming anything else.
  - The informative parts say so, and the references part marks every reference informative.
- Frontmatter (criterion 6):
  - `summary` is 155 characters and describes the new text, including deferred assignment, the ordered backlog and blockers.
  - `tags` include `blockers`, which matches the sibling dependency-tracking. `platforms` is empty, as research.md states the platforms have no bearing.
  - All five `related` UUIDs resolve in cookbook/index.json, and the intro and rationale link to them by `[rdid](cookbook:uuid)`.
  - `references` lists the 28 research sources, matching references.md.
- The review bar and review focus cover every rule, including the conditional ones: WBS, milestones, and blocked-by links where the task waits on a tracked item.
- Examples match the rules: the 3-week vague task, the split task with done test and time expectation, the visible-action example, layer split against vertical slices, and a blocked task with its link, note and dates.
- Rationale: it states which claims carry which rules and records the second-check refutation. It also explains why the size range closes no owner question. Its sourcing caveats (Wikipedia for PMI, the PRINCE2 wiki) match research.md.
- Cross-recipe consistency with the sibling `dependency-tracking`:
  - Both topics have rules on blocker reasons, blocked-by links and keeping resolved blockers. The objects differ (a blocked task here, a blocked dependency there), and the intro defers dependency tracking to that sibling.
  - Both draw their blocker rules from the same Magennis and Leopold source, and their strengths agree: keeping resolved blockers is SHOULD in both, and clustering stays an optional purpose.
  - Tags, platforms and the `related` links are consistent and bidirectional.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/task-breakdown`: 0 FAIL, 6 WARN.
- PASS: FM-01 to FM-13. `cookr validate` passed all 400 artifacts on frontmatter, links and index, and the index entry matches this folder.
- PASS: GF-01 to GF-03, the scope and conformance statements, roled parts, informative markings, named rules with research citations, `research/` present, and build-bar items naming their rules. GF-04 (no `## Compliance` section) passes because the review-bar and build-bar parts take its place.
- WARN 1: `task-sized-hours-to-a-few-days` bundles several requirements and puts its reasoning ("since a task of a week or more…") in the rule text.
- WARN 2: `blocked-task-references-blocker` bundles the reason and the named blocker.
- WARN 3: subjective wording in `tasks-specific-and-actionable`, `blocked-task-references-blocker` and `task-sized-hours-to-a-few-days` ("specific enough", "clear enough", "brief", "small enough").
- WARN 4: the Milestones group holds a single rule.
- WARN 5: long lists. What a reviewer looks for has 13 items and A build must establish has 30.
- WARN 6: there is no Slots part, though the rules leave values to the team. routing.md declares no slots.
- Outside this artifact, the whole-cookbook validate fails on other topics: `dependency-tracking` has undeclared slots, and `debug-mode` and `feature-flags` have rules citing prior text. None of these is in task-breakdown.

lint: clean

verdict: pass
