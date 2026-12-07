# Review: dependency-tracking

## Findings

- `what-a-reviewer-looks-for.md`, third sentence: "statuses come from the team's preset list, its `dependency-status-vocabulary`, which can mark a dependency blocked". This check asks more than any rule or the slot. `dependency-status-values` asks only that a status comes from the vocabulary. The `dependency-status-vocabulary` line in `slots.md` accepts any list or flag set "that can mark a dependency blocked or at risk". The slot's own example of Linear's On track, At risk and Off track health has no blocked value (claim `linear-health-values`). The author's dispute L2.4 also says that no claim requires a blocked value. A team that uses the Linear health set keeps every rule and the slot, but it would still fail this check. This is the only instance in the changed text: the build line for `dependency-status-values` and the slot line were not changed and do not require a blocked value. Fix: write "which can mark a dependency blocked or at risk", which matches the slot, or drop the clause.
- `intro.md` scope against the outward dependencies added this round: the scope sentence says the guideline covers "its delivery dependencies: what it waits on from other teams, vendors, support functions, tasks and decisions". The opening paragraph says "Identify the delivery dependencies a team waits on". The changed text now also asks for the outward dependencies other projects raise on the team, so the rules reach past the stated scope (recipe-quality completeness and cross-recipe-consistency: the scope must match what the rules cover). This happens in four places: `rules.md` `identify-dependencies-during-planning` ("the outward ones other projects raise on it"), its line in `a-build-must-establish.md`, step 1 of `recording-and-tracking-a-dependency.md`, and the first sentence of `what-a-reviewer-looks-for.md`. Within the rule itself, "the dependencies its work needs" also sits badly with "the outward ones other projects raise on it". Fix: widen the scope sentence and the opening paragraph of `intro.md` to cover the outward dependencies other projects raise on the team. In `identify-dependencies-during-planning`, write "identify its dependencies" in place of "the dependencies its work needs". This keeps the rule's citation of `apm-document-type-source-spec-timeline`, whose quote has the project document its interdependencies with a type of inward or outward.

## Checked

- Every rule cites claims that exist in research.json, and some verdict names each one. No rule cites a `-prior` claim. Every claim named by a `supported` or `new` verdict is cited by at least one rule (this was checked by a script over `rules.md` and research.json).
- `identify-dependencies-during-planning` now adds `apm-document-type-source-spec-timeline`, which the rule's own verdict names. Its quote ("type (inward/outward)") supports documenting outward dependencies at SHOULD.
- `map-internal-and-external-dependencies` now marks each dependency internal or external. That follows `apm-prince2-internal-external` at SHOULD. The rationale's sentence separating the mark from the `dependency-type-vocabulary` type was not changed and still holds.
- `dependency-has-type-and-status` restores "timeline" and defines it as the need-by date that `dependency-has-need-by-date` requires. This is the second fix review-1 R1.2 offered ("state in that rule that the dependency's timeline is its need-by date"), so there is no second date field and no unmerged overlap. The build line matches.
- `review-dependencies-at-regular-points` is still one merged rule at SHOULD with the five claims of R1.1. Its build line now names both lifelong tracking and review at the cadence.
- `include-dependencies-in-status-reports` restores the dependencies themselves to the standard status reports. `govs002-report-risks-interdependencies` supports this by close inference, as its trust basis says, and the build line matches.
- `at-risk-dependency-reviewed-against-milestones` now adds the effect on the deliverables that wait on the dependency and cites `apm-dependency-statement` ("in order for us to deliver AA"), which `test-assumed-dependency`'s and `dependency-has-need-by-date`'s verdicts name. The strength stays SHOULD, and the build line and reviewer text match.
- `escalate-when-forecast-to-miss-need-by-date` drops "clearly". `prince2-exception-forecast` raises an exception when a deviation is forecast, and the cited tracker claims mark an off-track or violated dependency before the date. The rule and its bars now agree.
- Step 5 of the how-to restores counting the days blocked. The part is labelled informative ("one way to keep the rules"), `count-days-dependency-blocked` stays MAY, and the rationale still calls it an option, so no strength rises.
- In the Linear tool line, "in the issue sidebar" matches the `linear-blocked-by-flags` quote.
- The rationale's third paragraph restores "no source fixes a type vocabulary" and "PRINCE2 gives only examples". Both match research.json's limitation ("No source fixes a dependency type vocabulary, a status vocabulary, a review cadence or an escalation threshold"), and neither repeats the sentence R1.4 deleted.
- References and frontmatter `references` restore the PI Objectives, Kanban Guide English, prince2.wiki Manage_by_exception, the two Jira Plans URLs and the IEEE Computer Society article. These are only references: no rule cites them, and the rationale does not claim them as evidence.
- Disputes were checked against research.json. No claim mentions stakeholders, partners, a short list, steering reviews or status meetings, or a flag visible to everyone in the space. No claim gives an assumption a verifying owner or records a re-scope. The limitations list the Atlassian RAID-log articles and the University of Essex page as unreadable, and the University of Essex entry says the other side's own log is not quoted. `linear-update-staleness` carries the second check's partial refutation.
- `routing.md` has no Replace, Leave out or real-split entries, and `owner-list.md` is empty. All four slots are declared and named by their rules, and no changed rule fixes a slot value.
- Frontmatter: the summary (155 characters) still describes the text, and the tags, `platforms: []` and the four `related` UUIDs are unchanged and still fit.
- `cookr roles check` returns ok: 30 rules, no findings.

## Rulings

- L2.1: disputed-accepted — the outward dependencies are now in the build line, and the dispute is right that no claim names stakeholders or partners (the identification claims name planners, engineers and the teams involved).
- L2.2: fixed — `map-internal-and-external-dependencies` and its build line now mark each dependency internal or external.
- L2.3: disputed-accepted — `apm-test-assumption`, `apm-dependency-statement` and `projectone-never-assume-on-time` give an assumption no verifying owner.
- L2.4: disputed-accepted — no claim requires a short list or a blocked value, and `linear-health-values` has none.
- L2.5: fixed — `what-a-reviewer-looks-for.md` now checks that each status is tracked for the dependency's whole life.
- L2.6: fixed — the rule, its build line ("each dependency threatening the project was reviewed for its effect on milestones") and the reviewer text carry it in full.
- L2.7: disputed-accepted — `apm-rescope-extreme` permits re-scoping, and no claim asks for a record of it.
- L2.8: disputed-accepted — `stale-status-is-a-signal` rests only on `linear-update-staleness`, which the second check partly refuted and which describes one tool's optional feature. Review-1 R1.3 lowered it to MAY.
- L2.9: disputed-accepted — research.json lists the Atlassian RAID-log articles as unreadable, so no claim supports a Category column.
- L2.10: disputed-accepted — the other team's own log rests on the University of Essex page and the Dependency category on the RAID-log articles. research.json lists both as unreadable.
- L2.11: disputed-accepted — no claim asks for short lists. Everything else in the sentence is carried.
- L2.12: disputed-accepted — a stale status as a warning at SHOULD rests only on the partly refuted, single-tool `linear-update-staleness`, so it is MAY (R1.3).
- L2.13: fixed — the rationale now says "no source fixes a type vocabulary" and "PRINCE2 gives only examples".
- L2.14: fixed — `identify-dependencies-during-planning` and step 1 of the how-to now capture the outward dependencies other projects raise.
- L2.15: disputed-accepted — the RAID log rests only on unreadable Atlassian articles. The one place the team reads is carried by `keep-one-source-of-truth-for-a-dependency` and step 3.
- L2.16: fixed — steps 3 and 4 of the how-to, `dependency-has-type-and-status` and `dependency-status-values` carry the instruction. Only the lossless mapping pointed at the rationale.
- L2.17: fixed — step 5 again counts the days blocked without a condition.
- L2.18: fixed — "in the issue sidebar" is restored to the Linear line.
- L2.19: disputed-accepted — `jira-flag` does not say the flag is visible to everyone in the space.
- L2.20: fixed — the IEEE Computer Society article is back in References and frontmatter `references`.
- L2.21: fixed — the configure-dependencies and program-board URLs are restored.
- L2.22: fixed — PI Objectives and its URL are restored.
- L2.23: fixed — the kanbanguides.org/english/ URL is restored.
- L2.24: fixed — the prince2.wiki/Manage_by_exception URL is restored.
- L2.25: disputed-accepted — the outward dependencies are now in the rule, and no claim names stakeholders or partners (as in L2.1).
- L2.26: fixed — the rule now requires marking each dependency internal or external.
- L2.27: disputed-accepted — no claim gives the assumption a verifying owner or speaks of it being taken as known to everyone; `projectone-never-assume-on-time` is about on-time delivery only.
- L2.28: fixed — the timeline is restored to `dependency-has-type-and-status` as the need-by date, which is the fix R1.2 offered.
- L2.29: disputed-accepted — research.json's limitation says the other side's own log is not quoted from a fetched source (University of Essex, TLS failure).
- L2.30: fixed — the rule now keeps tracking each dependency's status throughout its lifecycle in the project.
- L2.31: fixed — the rule now carries "SHOULD review its dependencies at the regular points its `dependency-review-cadence` sets".
- L2.32: fixed — the rule again includes dependencies in the team's standard status reports.
- L2.33: fixed — the rule and its build line now include the effect on the deliverables that wait on the dependency.
- L2.34: fixed — "clearly" is removed.
- L2.35: disputed-accepted — no claim names status meetings or steering reviews. The cadence claims give sprint events, the Daily Scrum, intervals and continuous review.
- L2.36: fixed — the reviewer text now checks the outward dependencies and that each dependency is marked internal or external.
- L2.37: fixed — the reviewer text carries the preset list, lifelong tracking, review at the cadence, the standard status reports and a stale status. Only "short" is missing, which L2.4 and L2.11 show is unsupported. The new finding above covers the wording "can mark a dependency blocked".

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/dependency-tracking` (guideline v1.0.2), with cookr run from the adtoolkit rules-decide-phase-3 venv: CLEAN, 0 FAIL. The frontmatter fields are present and valid, the index entry and the four `related` UUIDs resolve, and the H1 matches the title. Heading levels are not skipped, and the summary, scope and conformance statements are present. Every part carries its role, and the informative parts are labelled. Every rule has a kebab-case name, an RFC 2119 keyword and a claim citation, and the `research/` folder exists. The Change History table runs newest first, and there are no placeholders. The repo-wide `cookr validate` fails, but none of its output names this artifact.

lint: clean

verdict: fail
