# Research brief: task-breakdown

- **Area:** `planning/project-management`
- **Topic:** `task-breakdown` (existing topic, re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`: its 33 rules, all in its `rules` part, `cookbook/guidelines/planning/project-management/task-breakdown/rules.md`, are verified anew)
- **Artifact:** `cookbook/guidelines/planning/project-management/task-breakdown`
- **Base commit:** `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain work decomposition and task assignment; method standards bodies and practitioner sources).
- **Research bar:** How-to / troubleshooting, no escalation (owner approval 2026-11-24, Owner questions 1 and 4).
  Any metric claim (a review cadence, a task size or a schedule accuracy backed by a study or survey) takes the
  *Statistical* bar of `guidelines/researching/process/research-methodology-and-sources`: name the study, its
  sample, its measure and its result, and score it on that bar.

## The topic

How work is broken into tasks: what makes a task specific and actionable, how large a task may be, one owner (assignee), a priority, acceptance or done criteria, the link from each task to its milestone, and how a blocked task names what it waits on.

The cookbook states general practice for any delivery team, not projectteam's: projectteam's `.dev-team-project/`
paths, its file formats and its specialist names stay in projectteam and are not researched.

**Not this topic's:**

- `cookbook/guidelines/planning/code-quality/spec-driven-development` rules writing a self-contained spec before code ("write a self-contained spec before code, separating planning from execution and ending with a verification step"); this topic rules how the planned work is split into owned, actionable tasks, and cites it.
- `cookbook/principles/steel-thread-first` ("Build the thinnest end-to-end slice through every boundary before breadth") is a principle for ordering slices; this topic cites it for slicing and does not restate it.
- Milestones themselves are `milestone-scheduling`'s; the general linking convention between records is `project-record-linking`'s.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the "platforms" are the method owners and standards bodies (PMI's PMBOK Guide and its
practice standards, ISO 21502, ISO 31000 where risk is concerned, AXELOS PRINCE2, the Scrum Guide, the
Kanban Guide, and the scaled frameworks SAFe and LeSS where they speak to it) and the published guidance of
the issue trackers teams use (GitHub Issues and Projects, Jira, Linear). Apple, Android and Windows have no
bearing on this topic; say so in one line rather than researching them. Where a standard is paywalled, use
its owner's own public summary or excerpt and say so in the claim's trust basis.

## Research questions (from the area plan, verbatim)

1. Best practice: how should work be broken into tasks: the size of a task, one owner, a priority, acceptance criteria, and the link from each task to its milestone?
2. Known solutions: how do work breakdown structures, user story splitting, INVEST, task checklists and the task fields of GitHub Issues, Jira and Linear compare?
3. Platform guidelines: what do the PMBOK Guide's WBS guidance, the Scrum Guide's sprint backlog and the Kanban Guide's work items say about breaking down and assigning work?
4. The expert's view: what do practitioners say teams get wrong with task lists (vague tasks, tasks too large, no owner, blocked tasks that never say why), and what to do instead?
5. **Actionable task wording**: find what practitioners require of an actionable task (a verb and an object, a done condition, a size limit), and state what a task's text says and how large a task may be.
6. **Task blocker naming**: find how trackers and practitioners record what a blocked task waits on, and state how a blocked task names its blocker.

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source
  catalogue for the domain. Primary sources (standards, method owners' guides, the trackers' own documentation)
  come before secondary ones (practitioner articles, books); use a secondary source only for what no primary
  source covers, and say so in the claim's trust basis.
- Score each claim 0–100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`,
  applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`,
  `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- This is a whole-topic re-run. The artifact's existing `research/` (research.json and research.md) is
  replaced, not extended: write both files anew from sources you fetch now. The old research, the rules' old
  `(claim: ...)` citations and the rest of the artifact's text are never evidence; claim ids may be reused
  only for claims you source afresh.
- Verify every rule listed below. Each is quoted **verbatim**, with the file it is in and the base commit, as
  a claim to check, never as a source. Never restate or summarize a rule.
- Decide each verdict by `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`, in order:
  rule 2 (strength: `supported` only at the rule's stated strength; `contradicted` when the sources support a
  lower strength or find against it, research.md saying which strength they support; `unsupported` only when
  no source speaks to the practice), then rule 4 (a value, cadence, scale, vocabulary or policy no source
  fixes becomes a `slot`, named in kebab-case, which the artifact's `## Slots` part will declare; a rule that
  carried such a value also names its `<rule-name>-prior` claim), then a real split only when all three of
  its conditions hold. No rule and no claim may carry a team's words: no team or specialist names.
- A rule the research does not support at its stated strength, finds against, or turns into a slot is recorded
  as its own `<rule-name>-prior` claim, `source_type` `prior cookbook text`, its one citation `title`
  `task-breakdown (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/task-breakdown/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above (the plan's Missing subjects) owes at least one `new` verdict, unless a listed rule already
  covers it.
- `open_questions` holds exactly the `split` verdicts' questions and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/planning/project-management/task-breakdown/rules.md` at the cookbook base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, as a claim to
check, never as a source. Each rule's name is its own `**name**`, fixed from here on; the verdicts key on it.
A rule's trailing `(claim: ...)` names a citation into the research this re-run replaces: it is part of the
quoted text, not evidence.

### Breaking the work down

1. **break-down-assign-and-prioritize-tasks** (RFC keyword SHOULD):

   > **break-down-assign-and-prioritize-tasks**: Planning SHOULD break each backlog item too big to finish in hours to a couple of days into smaller tasks. (claims: refinement-breaks-down-and-sizes, decompose-to-one-day-or-less, github-sub-issues-break-down-work)

2. **work-has-a-responsible-owner** (RFC keyword SHOULD):

   > **work-has-a-responsible-owner**: Each piece of work that is broken into tasks, such as a work package or a parent item, SHOULD have a person or team responsible for it. (claims: nasa-ram-assigns-responsibility, prince2-work-package-assigns-products)

3. **breakdown-covers-all-scope** (RFC keyword SHOULD):

   > **breakdown-covers-all-scope**: A breakdown SHOULD include all of the work in the project's scope, project management included. (claims: wbs-hundred-percent-rule, nasa-wbs-defines-all-work)

4. **work-package-activities-add-up** (RFC keyword SHOULD):

   > **work-package-activities-add-up**: In a work breakdown structure, the activities in each work package SHOULD add up to all of the work needed to complete that work package. (claim: wbs-hundred-percent-rule)

5. **split-into-vertical-slices** (RFC keyword SHOULD):

   > **split-into-vertical-slices**: A story or backlog item SHOULD be split into vertical slices, each defined by the outcome it delivers, rather than by architectural layer (one item for the UI, another for the database). (claims: split-vertically-not-by-layer, wbs-outcomes-not-actions)

6. **doers-size-their-tasks** (RFC keyword SHOULD):

   > **doers-size-their-tasks**: Tasks SHOULD be sized by the people who will do them, not sized by management and handed down. (claims: doers-estimate-their-tasks, refinement-breaks-down-and-sizes, developers-own-the-sprint-backlog)

### Task size

7. **task-sized-hours-to-a-few-days** (RFC keyword SHOULD):

   > **task-sized-hours-to-a-few-days**: A task SHOULD be small enough to finish in hours to a couple of days; a task of a week or more has not been broken down enough. (claims: small-tasks-hours-to-days, decompose-to-one-day-or-less, not-small-enough-is-the-pitfall)

8. **split-large-estimates** (RFC keyword SHOULD):

   > **split-large-estimates**: A task estimated at a week or more SHOULD be broken into smaller tasks. (claims: linear-break-up-large-estimates, small-tasks-hours-to-days, not-small-enough-is-the-pitfall)

9. **split-unestimable-tasks** (RFC keyword SHOULD):

   > **split-unestimable-tasks**: A task whose duration cannot be estimated, because the work behind it has not been thought through, SHOULD be broken into smaller tasks. (claims: large-chunky-tasks-hide-design, linear-break-up-large-estimates, task-title-states-the-task)

10. **story-fits-one-iteration** (RFC keyword SHOULD):

   > **story-fits-one-iteration**: A user story above the tasks SHOULD be small enough to finish within one iteration. (claim: stories-small-enough-for-an-iteration)

11. **work-package-within-eighty-hours** (RFC keyword SHOULD):

   > **work-package-within-eighty-hours**: In a work breakdown structure, a lowest-level work package SHOULD be no more than about 80 hours of effort. (claim: wbs-eighty-hour-heuristic)

12. **work-package-within-one-reporting-period** (RFC keyword SHOULD):

   > **work-package-within-one-reporting-period**: In a work breakdown structure, a lowest-level work package SHOULD take no longer than one reporting period. (claim: wbs-eighty-hour-heuristic)

### Task wording

13. **tasks-specific-and-actionable** (RFC keyword SHOULD):

   > **tasks-specific-and-actionable**: Each task SHOULD be specific enough that everyone on the team can understand what it involves. (claim: task-specific-enough-to-understand)

14. **task-states-its-outcome** (RFC keyword SHOULD):

   > **task-states-its-outcome**: Each task SHOULD describe a concrete piece of work with a defined outcome. (claim: task-specific-enough-to-understand)

15. **task-serves-its-story** (RFC keyword SHOULD):

   > **task-serves-its-story**: Each task SHOULD contribute to the story it belongs to. (claim: smart-task-time-boxed)

16. **task-title-states-the-task** (RFC keyword SHOULD):

   > **task-title-states-the-task**: Each task's title SHOULD state directly, in plain language, what the task is. (claim: task-title-states-the-task)

17. **task-names-visible-action** (RFC keyword SHOULD):

   > **task-names-visible-action**: Each task's text SHOULD name a physical, visible action, so that anyone can tell it was done, rather than a vague verb such as "think". (claim: next-action-physical-and-visible)

18. **task-has-done-test** (RFC keyword SHOULD):

   > **task-has-done-test**: Each task SHOULD carry a done test the team agrees on: the conditions the work must meet to count as done. (claims: task-has-a-done-test, scrum-definition-of-done, kanban-define-started-and-finished, next-action-physical-and-visible)

19. **done-test-is-pass-fail** (RFC keyword SHOULD):

   > **done-test-is-pass-fail**: A task's done test SHOULD be a set of measurable pass/fail statements. (claims: acceptance-criteria-measurable-not-vague, task-has-a-done-test)

20. **task-has-time-expectation** (RFC keyword SHOULD):

   > **task-has-time-expectation**: Each task SHOULD carry a time expectation, not necessarily a formal estimate, so the person doing it knows when to seek help. (claim: smart-task-time-boxed)

### Ownership and order

21. **started-task-has-one-owner** (RFC keyword SHOULD):

   > **started-task-has-one-owner**: Once work on a task begins, the task SHOULD have exactly one assignee, the person directly responsible for it, even where the tracker allows several. (claims: single-accountable-owner, assign-when-work-begins, github-assignees)

22. **backlog-is-kept-ordered** (RFC keyword SHOULD):

   > **backlog-is-kept-ordered**: The backlog SHOULD be kept ordered, as a ranked list or by a tracker's priority levels. (claims: backlog-is-ordered, linear-priority-levels)

23. **task-has-assignee-and-priority** (RFC keyword MUST):

   > **task-has-assignee-and-priority**: Each todo MUST pass this check: Every todo has an assignee and priority (claim: task-has-assignee-and-priority-prior)

### Milestones

24. **link-tasks-to-milestones** (RFC keyword SHOULD):

   > **link-tasks-to-milestones**: Where a project uses milestones, each task SHOULD be linked to the milestone it serves (in Scrum, the Sprint Goal). (claims: nasa-tasks-and-milestones-from-wbs, github-milestones-group-issues, linear-issue-in-one-project, sprint-goal-links-the-work)

25. **task-milestone-must-exist** (RFC keyword MUST):

   > **task-milestone-must-exist**: A todo's milestone MUST pass this check: no todo is assigned to a nonexistent milestone (claim: task-milestone-must-exist-prior)

### Blocked tasks

26. **identify-blocked-tasks-and-blockers** (RFC keyword SHOULD):

   > **identify-blocked-tasks-and-blockers**: The team SHOULD identify each blocked task, and what blocks it, when it reviews its active work, as in a Daily Scrum. (claims: daily-scrum-identifies-impediments, kanban-unblock-blocked-work)

27. **mark-blocked-tasks** (RFC keyword SHOULD):

   > **mark-blocked-tasks**: Where the tracker allows it, a blocked task SHOULD be marked as blocked, so it shows apart from work that is not waiting. (claims: trackers-record-blocked-by-links, jira-flag-with-reason, waiting-for-names-whom)

28. **remove-identified-blockers** (RFC keyword SHOULD):

   > **remove-identified-blockers**: The team SHOULD act to remove each blocker it identifies. (claims: kanban-unblock-blocked-work, daily-scrum-identifies-impediments)

29. **blocker-links-the-blocking-item** (RFC keyword SHOULD):

   > **blocker-links-the-blocking-item**: Where a blocked task waits on a tracked item, it SHOULD record that item as a "blocked by" link from the blocked task. (claim: trackers-record-blocked-by-links)

30. **blocker-states-reason** (RFC keyword SHOULD):

   > **blocker-states-reason**: A blocked task SHOULD carry, on the item itself, a brief note with enough text to name the cause of the block. (claims: blocker-note-states-reason-and-dates, jira-flag-with-reason)

31. **blocker-records-dates** (RFC keyword MAY):

   > **blocker-records-dates**: A blocker note MAY record the date the block started and the date it was resolved. (claim: blocker-note-states-reason-and-dates)

32. **keep-resolved-blockers** (RFC keyword SHOULD):

   > **keep-resolved-blockers**: Resolved blocker notes SHOULD be kept, not thrown away, so they can be clustered to improve the process. (claim: blocker-note-states-reason-and-dates)

33. **blocked-task-references-blocker** (RFC keyword MUST):

   > **blocked-task-references-blocker**: A blocked todo MUST pass this check: blocked todos reference a specific blocker (claim: blocked-task-references-blocker-prior)
