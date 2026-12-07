# Review: task-breakdown

## Findings

- `rules.md`, **task-sized-hours-to-a-few-days**, and every place that repeats its bound: the rule's text sets the bound at "hours to a couple of days", which is narrower than the rule's own name ("a few days"), than research.md's summary ("to pieces of hours to a few days") and than the DORA claim it cites (`not-small-enough-is-the-pitfall`: "individual features take no more than a few days to develop"); only Spolsky's 2 to 16 hours gives "a couple of days". The rationale then misattributes the narrower figure to DORA. Every instance: (1) `rules.md` task-sized-hours-to-a-few-days, "small enough to finish in hours to a couple of days"; (2) `a-build-must-establish.md` line `task-sized-hours-to-a-few-days`, "too big to finish in hours to a couple of days"; (3) `a-complete-review-must-establish.md` bullet 4, "too big for hours to a couple of days"; (4) `what-a-reviewer-looks-for.md` bullet 6, "too big to finish in hours to a couple of days"; (5) `rationale.md` paragraph 2, "DORA and Spolsky independently give hours to a couple of days" and "settles on the sources' range of hours to a couple of days". Fix: write the bound as "hours to a few days" in (1) to (4), the range the cited claims jointly support and the rule's name states (Scrum's one day or less and Spolsky's 2 to 16 hours fall inside it; DORA's week stays the outer limit), and in (5) attribute the figures correctly: Spolsky 2 to 16 hours, DORA no more than a few days, both with a week as too big, so the sources' range is hours to a few days.
- Sibling `issue-tracking` (routed there, criteria 7): its rule **every-issue-has-one-owner** ("Each issue SHOULD be assigned to exactly one person at all times until it is closed", claim `issue-has-one-owner`, a Spolsky quote about bugs) contradicts this guideline's **defer-assignment-until-work-starts** and its how-to step 6 ("A task still waiting in the backlog has no assignee yet") for any task tracked as an issue, as this guideline's own GitHub sub-issue and Linear examples are; task-breakdown's research contradicted the very practice of assigning every todo up front. Cookbook-compliance `must-not-contradict-applicable-guidelines` / `must-satisfy-all-applicable-guidelines-together`. Fix (in issue-tracking): narrow **every-issue-has-one-owner** to what its claim supports, a defect or bug report, or carve out a backlog task not yet started, linking to [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a); task-breakdown's text needs no change for this one.

## Checked

- Mechanical citation check (script over `rules.md` and `research.json`): all 30 named rules end with exactly one `(claim: …)`/`(claims: …)` citation and nothing after it; every cited id exists in research.json and is named by some verdict; no rule cites a `-prior` claim.
- Verdict coverage: every `supported` and `new` verdict is a rule of its own name or is mapped in renames.json to a rule that exists (`break-down-assign-and-prioritize-tasks` and `split-large-estimates` → `task-sized-hours-to-a-few-days`; `blocker-states-reason` and `blocker-names-whom-or-what-it-waits-on` → `blocked-task-references-blocker`); every claim named by a non-prior verdict is cited by at least one rule; artifact.json `rule_aliases` matches renames.json.
- Strength rule: no rule carries MUST; every rule is SHOULD/SHOULD NOT except `blocker-records-dates` (MAY, from "some teams record") and the MAY carve-out in `backlog-is-kept-ordered` (from `linear-priority-optional`). The refuted claim `pre-assigning-undermines-self-management` (trust 40) is cited only by `defer-assignment-until-work-starts`, at SHOULD, and the rationale records the refutation. No "citation dropped" corrections exist.
- Contradicted rules replaced from their routed claims, never in prior words: `task-has-assignee-and-priority` is rewritten as `defer-assignment-until-work-starts` (assign-when-work-begins, pre-assigning-undermines-self-management), `started-task-has-one-owner` (single-accountable-owner) and `backlog-is-kept-ordered` with its priority-optional MAY (backlog-is-ordered, linear-priority-optional); `blocked-task-references-blocker` is rewritten at SHOULD from github-define-blocked-by, jira-flag-with-reason and blocker-note-states-reason, with no "todo"/"MUST pass this check" wording left.
- Unsupported `task-milestone-must-exist` is left out (returned to its team); its absence is not a finding, and the rationale says no rule states it.
- Merges: the three size rules merged into `task-sized-hours-to-a-few-days` and the three blocker-note rules merged into `blocked-task-references-blocker` all stand at SHOULD, the lowest strength among the merged rules. No two remaining rules require the same practice (`split-unestimable-tasks` vs size, `story-fits-one-iteration` vs task size, the two WBS limits, `work-has-a-responsible-owner` vs `started-task-has-one-owner`, and the note/link/mark/identify blocker rules each cover a distinct practice).
- No real splits, open questions or slots in owner-list.md and routing.md; the guideline declares no `## Slots` and fixes no slotted value.
- Rule-to-claim fidelity checked rule by rule (e.g. `tasks-do-not-overlap` at SHOULD NOT from wbs-no-overlap and Wake; `done-test-is-pass-fail` from Scrum Alliance and Atlassian; `link-tasks-to-milestones` conditioned on projects that use milestones; `blocker-links-the-blocking-item` conditioned on a tracked blocking item); apart from the size-bound finding, each rule states what its claims support.
- Roled structure (guideline-formatting): intro with `# Task Breakdown` matching the title; Rules; two how-to parts; Examples; What a reviewer looks for; A complete review must establish; A build must establish; Rationale; References; Change History last. `cookr roles check` passes: ok, 30 rules, no findings, four skills generated.
- `## A build must establish` has exactly one line per named rule (30 lines, 30 rules), each naming a real rule.
- Review-focus, review-bar, how-to and examples agree with the rules (vertical vs layer split example, visible-action vs vague-verb example, blocked-task example with link, note and dates).
- Frontmatter: `summary` is 155 characters and describes the new text (small non-overlapping tasks, done test, doer sizing, assign at start, ordered backlog, blockers); `tags` fit; `platforms` is `[]` (platform-neutral topic); `related` holds five UUIDs, each resolving (steel-thread-first, spec-driven-development, milestone-scheduling, project-record-linking, dependency-tracking) and each linked in the body as `[adc.…](cookbook:<uuid>)`; `references` lists every source in the References part. Version, modified and Change History left to stage 5.
- RFC 2119 keywords are upper-case and used with their defined meaning; no weaker synonyms in normative text.
- `cookr validate` reports no finding for task-breakdown (its failures are in other topics: feature-flags, debug-mode, flaky-test-prevention).
- Compiled the guideline with `cookr compile` to read it as one document, then deleted the compiled `task-breakdown.md`.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/task-breakdown` (it checked the compiled doc by hand against guideline-formatting; it ran cookr from `~/.cache/grow-cookbook/cookr-venv/bin/python`, as it reported the named adtoolkit venv path unavailable to it):

- PASS: FM-01 to FM-05, FM-07 to FM-10 (id, type, version, license, copyright, dates, summary); FM-03 (index.json entry and rdid `adc.guideline.planning.project-management.task-breakdown`); FM-06 (required fields); FM-11 (H1 matches title); FM-11a (`cookr validate` reports nothing for this artifact); FM-12 (change history); FM-13 (no placeholders); GF-01 (summary and scope follow the H1); GF-02 (H3-grouped named rules); GF-03 (RFC 2119 keywords); unique kebab-case rule names, each citing claims; research folder present; all parts roled; informative parts labelled.
- WARN: GF-04, no `## Compliance` section (replaced by the review-bar and build-bar parts).
- WARN: the intro states scope but no explicit conformance statement ("A team following this guideline meets the rules below" comes close).

```
=== LINT SUMMARY ===
Artifact: task-breakdown
Type: guideline
Pass: 25 | Warn: 2 | Fail: 0
RESULT: CLEAN — artifact passes all checks.
```

lint: clean

verdict: fail
