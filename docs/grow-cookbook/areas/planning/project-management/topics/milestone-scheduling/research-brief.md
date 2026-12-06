# Research brief: milestone-scheduling

- **Area:** `planning/project-management`
- **Topic:** `milestone-scheduling` (existing topic, re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`: its 37 rules, all in its `rules` part, `cookbook/guidelines/planning/project-management/milestone-scheduling/rules.md`, are verified anew)
- **Artifact:** `cookbook/guidelines/planning/project-management/milestone-scheduling`
- **Base commit:** `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain project scheduling; method standards bodies and practitioner sources).
- **Research bar:** How-to / troubleshooting, no escalation (owner approval 2026-11-24, Owner questions 1 and 4).
  Any metric claim (a review cadence, a task size or a schedule accuracy backed by a study or survey) takes the
  *Statistical* bar of `guidelines/researching/process/research-methodology-and-sources`: name the study, its
  sample, its measure and its result, and score it on that bar.

## The topic

How a team defines milestones, sequences the work between them, sets target dates, keeps the schedule current, checks its dependency chains for cycles and finds the critical path, and accounts for every at-risk or blocked milestone.

The cookbook states general practice for any delivery team, not projectteam's: projectteam's `.dev-team-project/`
paths, its file formats and its specialist names stay in projectteam and are not researched.

**Not this topic's:**

- Delivery dependencies on other teams and vendors are `dependency-tracking`'s; tasks and their blockers are `task-breakdown`'s; the general linking convention between records is `project-record-linking`'s.
- `cookbook/guidelines/implementing/code-quality/use-roadmaplib` rules a library's use for roadmap files, not scheduling; no bearing.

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

1. Best practice: how should a team set milestones, sequence the work between them, set target dates and keep the schedule current?
2. Known solutions: how do milestone plans, roadmaps, Gantt charts, critical path method and rolling-wave planning compare for a software team, and which do GitHub milestones, Jira and Linear cycles support?
3. Platform guidelines: what do the PMBOK Guide's schedule guidance, ISO 21502 and the Scrum and Kanban Guides say about milestones, dates and forecasting?
4. The expert's view: what do delivery leads say teams get wrong with schedules (dates without dependencies, no buffer, milestones blocked with no reason recorded), and what to do instead?
5. **Milestone cycle detection**: find how scheduling practice and tools detect cycles in a dependency chain and find the critical path, and state how a milestone plan is checked so its chains hold no cycle.
6. **Blocked milestone accounting**: find how practitioners tie a milestone's status to the risks and issues that explain it, and state the rule that every blocked or at-risk milestone names the issue or risk that blocks it.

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
  `milestone-scheduling (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/milestone-scheduling/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above (the plan's Missing subjects) owes at least one `new` verdict, unless a listed rule already
  covers it.
- `open_questions` holds exactly the `split` verdicts' questions and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/planning/project-management/milestone-scheduling/rules.md` at the cookbook base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, as a claim to
check, never as a source. Each rule's name is its own `**name**`, fixed from here on; the verdicts key on it.
A rule's trailing `(claim: ...)` names a citation into the research this re-run replaces: it is part of the
quoted text, not evidence.

### Defining milestones

1. **define-and-sequence-milestones** (RFC keyword SHOULD):

   > **define-and-sequence-milestones**: Planning SHOULD define the project's milestones, put them in sequence and record the dependency chains between them. (claims: sequence-with-logic, milestones-are-zero-duration-key-events, github-milestones-due-date-progress, github-projects-roadmap-dates, linear-milestones-optional-date, linear-project-dependencies, jira-plan-dependencies, safe-planning-board-milestones)

2. **track-milestone-progress** (RFC keyword SHOULD):

   > **track-milestone-progress**: Each milestone's progress SHOULD be tracked, for example as the completion of the work linked to it. (claims: github-milestones-due-date-progress, linear-milestones-optional-date)

3. **milestone-marks-a-key-event** (RFC keyword SHOULD):

   > **milestone-marks-a-key-event**: A milestone SHOULD mark a key event or stage of the project as a point in time with no duration. (claim: milestones-are-zero-duration-key-events)

4. **schedule-has-start-and-finish-milestones** (RFC keyword SHOULD):

   > **schedule-has-start-and-finish-milestones**: The schedule SHOULD include a milestone for the project's start and one for its finish. (claim: milestones-are-zero-duration-key-events)

5. **work-is-not-a-milestone** (RFC keyword SHOULD):

   > **work-is-not-a-milestone**: Work SHOULD be scheduled as activities leading to a milestone, not represented as milestones. (claim: too-many-milestones-mask-work)

6. **keep-milestones-few** (RFC keyword SHOULD):

   > **keep-milestones-few**: A schedule SHOULD NOT carry so many milestones that the activity sequences most likely to delay them become hard to identify. (claim: too-many-milestones-mask-work)

7. **document-standard-milestones** (RFC keyword MAY):

   > **document-standard-milestones**: Where a team uses a standard set of milestones, it MAY document each with a description, completion criteria, a reference to its place in the work breakdown and the authority that decides it is reached. (claim: standard-milestones-documented-with-criteria)

8. **one-place-for-the-target-date** (RFC keyword SHOULD):

   > **one-place-for-the-target-date**: A target ship date SHOULD be tracked in a single place, not spread across several fields. (claim: github-define-blocked-by-and-one-target-date)

### Sequencing by logic

9. **link-milestones-by-logic-not-fixed-dates** (RFC keyword SHOULD):

   > **link-milestones-by-logic-not-fixed-dates**: Milestones and the activities between them SHOULD be sequenced by logic links, each activity having at least one predecessor and one successor, rather than placed by fixed dates. (claims: sequence-with-logic, missing-logic-justified, hard-constraints-defeat-cpm, github-define-blocked-by-and-one-target-date, linear-project-dependencies, jira-plan-dependencies)

10. **justify-missing-logic** (RFC keyword MUST):

   > **justify-missing-logic**: An activity other than the start and finish milestones that has no predecessor or no successor MUST be justified in the schedule documentation. (claim: missing-logic-justified)

11. **no-hard-constraints-in-the-baseline** (RFC keyword SHOULD):

   > **no-hard-constraints-in-the-baseline**: The baseline schedule and the official status updates SHOULD NOT carry hard date constraints. (claims: avoid-hard-date-constraints, hard-constraints-defeat-cpm)

12. **justify-unavoidable-hard-constraints** (RFC keyword MUST):

   > **justify-unavoidable-hard-constraints**: A hard date constraint that cannot be avoided MUST be justified in the schedule's basis document by the event outside the schedule that controls it. (claim: avoid-hard-date-constraints)

### Cycles and the critical path

13. **milestone-chains-have-no-cycles** (RFC keyword MUST):

   > **milestone-chains-have-no-cycles**: The dependency chains between milestones MUST have no cycles. (claims: assess-network-for-circular-logic, topological-order-iff-acyclic)

14. **check-chains-by-topological-sort** (RFC keyword SHOULD):

   > **check-chains-by-topological-sort**: A milestone plan's dependency chains SHOULD be checked for cycles by a topological sort of the dependency links exported from the tracker, a sort that completes only when the links hold no cycle. (claims: topological-order-iff-acyclic, assess-network-for-circular-logic, jira-cyclic-links-detected-after, ms-project-refuses-circular-dependency)

15. **report-the-cycle-found** (RFC keyword SHOULD):

   > **report-the-cycle-found**: A cycle check that fails SHOULD report the cycle it found, by the milestones or links in it. (claims: topological-order-iff-acyclic, jira-cyclic-links-detected-after)

16. **identify-the-critical-path** (RFC keyword SHOULD):

   > **identify-the-critical-path**: Once its chains are acyclic, the schedule SHOULD identify its critical path: the longest-duration path through the logic-linked activities, which sets the earliest finish date. (claims: critical-path-is-longest-path, critical-path-is-dag-longest-path)

17. **critical-chain-is-an-option** (RFC keyword MAY):

   > **critical-chain-is-an-option**: A team MAY schedule by critical chain, which centres on keeping resources at a constant utilisation, instead of by critical path, which centres on the activities. (claim: critical-path-vs-critical-chain)

### Contingency

18. **hold-explicit-schedule-contingency** (RFC keyword SHOULD):

   > **hold-explicit-schedule-contingency**: The schedule SHOULD hold explicit contingency, a reserve of time for known risks and uncertainty, as separate contingency activities that can be monitored. (claims: schedule-contingency-is-explicit, risk-margin-not-padding)

19. **estimate-without-padding** (RFC keyword SHOULD):

   > **estimate-without-padding**: Activity durations SHOULD be estimated for most likely conditions, with no padding or margin for risk inside them. (claim: risk-margin-not-padding)

20. **size-contingency-by-risk-analysis** (RFC keyword MAY):

   > **size-contingency-by-risk-analysis**: A team MAY size its contingency with a schedule risk analysis: a statistical simulation of the schedule's risks that gives the reserve of time needed for a chosen level of confidence and identifies the high-priority risks. (claim: schedule-risk-analysis-sizes-contingency)

### Taking status

21. **status-against-a-status-date** (RFC keyword SHOULD):

   > **status-against-a-status-date**: Each schedule update SHOULD be taken against a stated status date, with every date before it an actual and every date after it a forecast. (claim: status-date-separates-actual-from-remaining)

22. **status-date-is-not-view-or-save-date** (RFC keyword SHOULD):

   > **status-date-is-not-view-or-save-date**: The date on which the schedule is viewed and its latest save date SHOULD NOT be used as its status date. (claim: status-date-not-view-date)

23. **update-on-a-regular-cadence** (RFC keyword SHOULD):

   > **update-on-a-regular-cadence**: The schedule SHOULD be updated regularly, at a cadence set by the project's duration, complexity and risk. (claims: update-regularly-track-finer-than-report, linear-project-health-updates, schedules-are-halfhearted)

24. **track-more-often-than-reported** (RFC keyword SHOULD):

   > **track-more-often-than-reported**: Progress SHOULD be tracked in the schedule more often than it is reported. (claim: update-regularly-track-finer-than-report)

### Milestone status and date changes

25. **milestone-has-status-and-target-date** (RFC keyword MUST):

   > **milestone-has-status-and-target-date**: Each milestone MUST pass this check: Every milestone has a status and target date (claim: milestone-has-status-and-target-date-prior)

26. **keep-a-baseline-and-report-variance** (RFC keyword SHOULD):

   > **keep-a-baseline-and-report-variance**: The team SHOULD keep a baseline schedule under change control and monitor each forecast against it, to reveal where a forecast milestone date differs from its baseline date and whether that variance affects downstream work. (claim: baseline-and-variance)

27. **explain-every-milestone-date-change** (RFC keyword SHOULD):

   > **explain-every-milestone-date-change**: Each status update SHOULD give the status of the key milestone dates, the finish date included, and explain any change to them. (claim: schedule-narrative-explains-changes)

28. **document-schedule-changes** (RFC keyword SHOULD):

   > **document-schedule-changes**: Every change made to the schedule during statusing SHOULD be documented, and each salient change justified along with its likely effect on later activities. (claim: schedule-narrative-explains-changes)

### At-risk and blocked milestones

29. **identify-at-risk-or-blocked-milestones** (RFC keyword SHOULD):

   > **identify-at-risk-or-blocked-milestones**: Each status update SHOULD identify the milestones that are at risk or blocked, from the late and overdue work, off-track dependencies, blocking links and flags that statusing and the tracker show. (claims: status-reveals-late-work, jira-off-track-warnings, jira-flag-impediment, github-issue-dependencies, linear-project-health-updates, github-status-updates)

30. **act-on-blocked-milestones** (RFC keyword SHOULD):

   > **act-on-blocked-milestones**: The team SHOULD raise what blocks a milestone when it reviews its active work, and act to remove it. (claims: kanban-unblock-and-age, scrum-impediments)

31. **at-risk-milestone-names-its-risk** (RFC keyword SHOULD):

   > **at-risk-milestone-names-its-risk**: A status update that reports a milestone at risk SHOULD name the risk or concern that puts it at risk. (claims: linear-project-health-updates, github-status-updates, prince2-issue-includes-concern, schedule-narrative-explains-changes)

32. **blocked-milestone-has-issue-or-concern** (RFC keyword MUST):

   > **blocked-milestone-has-issue-or-concern**: A blocked milestone MUST pass this check: no milestone is blocked without a corresponding issue or concern (claim: blocked-milestone-has-issue-or-concern-prior)

### Forecasting and committing to dates

33. **forecast-dates-from-history-as-ranges** (RFC keyword SHOULD):

   > **forecast-dates-from-history-as-ranges**: A forecast milestone date SHOULD be drawn from the team's history, its cycle times or its past estimate accuracy, and given as an elapsed time or a date paired with a probability. (claims: kanban-sle-forecast, evidence-based-scheduling)

34. **forecast-charts-do-not-replace-empiricism** (RFC keyword MAY):

   > **forecast-charts-do-not-replace-empiricism**: A team MAY forecast progress with burn-down, burn-up or cumulative flow charts, used alongside inspection of the work actually done and not in place of it. (claim: scrum-forecasting-practices)

35. **commit-after-uncertainty-narrows** (RFC keyword SHOULD):

   > **commit-after-uncertainty-narrows**: A team SHOULD NOT commit to a milestone date until the decisions that narrow the uncertainty in its estimate have been made. (claim: commit-after-cone-narrows)

36. **commit-near-term-forecast-later** (RFC keyword MAY):

   > **commit-near-term-forecast-later**: A roadmap MAY commit the next increment and present the increments after it only as forecasts. (claim: safe-roadmap-commit-near-forecast-far)

37. **fix-the-date-flex-the-scope** (RFC keyword MAY):

   > **fix-the-date-flex-the-scope**: A team MAY fix the time a piece of work gets, as an appetite or a fixed-length Sprint or cycle, and vary its scope to fit, planning against a goal rather than deriving the date from a fixed scope. (claims: fixed-time-variable-scope, scrum-sprint-fixed-length, scrum-product-goal-target, linear-cycles-not-releases)
