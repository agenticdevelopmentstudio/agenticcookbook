# Research brief: dependency-tracking

- **Area:** `planning/project-management`
- **Topic:** `dependency-tracking` (existing topic, re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`: its 28 rules, all in its `rules` part, `cookbook/guidelines/planning/project-management/dependency-tracking/rules.md`, are verified anew)
- **Artifact:** `cookbook/guidelines/planning/project-management/dependency-tracking`
- **Base commit:** `acd6422c8de2c268565d6ffdaf21f51f24769036` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain cross-team delivery dependencies; method standards bodies and practitioner sources).
- **Research bar:** How-to / troubleshooting, no escalation (owner approval 2026-11-24, Owner questions 1 and 4).
  Any metric claim (a review cadence, a task size or a schedule accuracy backed by a study or survey) takes the
  *Statistical* bar of `guidelines/researching/process/research-methodology-and-sources`: name the study, its
  sample, its measure and its result, and score it on that bar.

## The topic

How a delivery team maps and tracks the delivery dependencies it waits on (other teams, vendors, tasks, decisions; internal and external): each dependency's type, owner, status and need-by date, how one at risk or blocked is flagged and escalated before it delays a milestone.

The cookbook states general practice for any delivery team, not projectteam's: projectteam's `.dev-team-project/`
paths, its file formats and its specialist names stay in projectteam and are not researched.

**Not this topic's:**

- Software dependencies (libraries, OS frameworks) are `planning/code-quality/system-dependencies` and `implementing/security/dependency-security`'s, not this topic's: this topic is about delivery dependencies between teams, vendors, tasks, decisions and milestones.
- Milestone dependency chains, cycle detection and the critical path are `milestone-scheduling`'s; the general linking convention between records is `project-record-linking`'s.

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

1. Best practice: how should a delivery team map and track its dependencies on other teams, vendors, tasks and decisions: internal versus external, each with a type, an owner, a status and a need-by date?
2. Known solutions: how do dependency boards, SAFe's program board, RAID logs and the dependency links of Jira, Linear and GitHub Projects compare for tracking delivery dependencies?
3. Platform guidelines: what do the PMBOK Guide's schedule and stakeholder guidance, PRINCE2 and the scaled-agile frameworks (SAFe, LeSS) say about recording and managing dependencies between teams?
4. The expert's view: what do delivery leads say teams get wrong with dependencies (found late, no owner on the other side, status never updated), and what to do instead?
5. **Blocked dependency flagging**: find how teams mark a dependency at risk or blocked and escalate it before it delays a milestone, and state the status values a dependency carries and when a blocked one is escalated.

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
  `dependency-tracking (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:acd6422c8de2c268565d6ffdaf21f51f24769036:cookbook/guidelines/planning/project-management/dependency-tracking/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above (the plan's Missing subjects) owes at least one `new` verdict, unless a listed rule already
  covers it.
- `open_questions` holds exactly the `split` verdicts' questions and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/planning/project-management/dependency-tracking/rules.md` at the cookbook base commit `acd6422c8de2c268565d6ffdaf21f51f24769036`, as a claim to
check, never as a source. Each rule's name is its own `**name**`, fixed from here on; the verdicts key on it.
A rule's trailing `(claim: ...)` names a citation into the research this re-run replaces: it is part of the
quoted text, not evidence. A backticked kebab-case name in a rule (such as `dependency-status-vocabulary`) names
a slot the artifact's `## Slots` part declares at the base commit; the slots are quoted after the rules, as
context only: each slot's value is decided anew by rule 4 from the sources you fetch.

### Finding and recording dependencies

1. **identify-dependencies-during-planning** (RFC keyword SHOULD):

   > **identify-dependencies-during-planning**: A team SHOULD identify its dependencies during planning, together with the other teams, stakeholders and partners who know of hidden ones, and including the inbound dependencies other projects raise (claims: identify-dependencies-in-planning-with-others, safe-pi-planning-identifies-dependencies)

2. **map-internal-and-external-dependencies** (RFC keyword SHOULD):

   > **map-internal-and-external-dependencies**: A team SHOULD map each dependency it waits on, such as another team completing a component, an approval, a support function, a vendor or a decision from above, and mark whether it is internal, under the team's control, or external, beyond it (claims: internal-and-external-dependency-classes, dependency-examples-team-approval-vendor, support-functions-and-external-entities-main-delay)

3. **test-assumed-dependency** (RFC keyword SHOULD):

   > **test-assumed-dependency**: A delivery the team assumes another party will make SHOULD be given an owner who verifies the assumption and tests it until it is defined as a dependency, stated as what a named source delivers by the date the team needs it, rather than left assumed and taken as known to everyone (claims: test-assumed-dependency, dependency-statement-with-need-by-date, never-assume-everyone-knows)

4. **dependency-has-type-and-status** (RFC keyword SHOULD):

   > **dependency-has-type-and-status**: Each dependency SHOULD be documented with its type, taken from the team's `dependency-type-vocabulary`, its source, its specification, its timeline and its status (claims: document-dependency-type-source-timeline, raid-entry-owner-due-date-status, internal-and-external-dependency-classes, dependency-type-taxonomies-vary)


### Owners and need-by dates

5. **dependency-owner-agreed-on-both-sides** (RFC keyword SHOULD):

   > **dependency-owner-agreed-on-both-sides**: Each dependency SHOULD have agreed ownership of its management actions, with an owner who tracks its progress (claims: dependency-has-agreed-owner, raid-entry-owner-due-date-status, apm-common-difficulties)

6. **dependency-confirmed-by-other-side** (RFC keyword SHOULD):

   > **dependency-confirmed-by-other-side**: Each dependency SHOULD be communicated to the owner of the other project or team, so that the other side confirms it and tracks it in its own dependency log (claim: other-side-confirms-dependency)

7. **dependency-has-need-by-date** (RFC keyword SHOULD):

   > **dependency-has-need-by-date**: Each dependency SHOULD carry the date by which it is needed (claims: dependency-statement-with-need-by-date, raid-entry-owner-due-date-status, apm-common-difficulties)

8. **need-by-date-agreed-with-source** (RFC keyword SHOULD):

   > **need-by-date-agreed-with-source**: A dependency's need-by date SHOULD be agreed with the dependency's source, to confirm that the date is achievable, resources included (claim: agree-need-by-date-with-source)


### Keeping status current

9. **dependency-status-values** (RFC keyword SHOULD):

   > **dependency-status-values**: A dependency's status SHOULD be taken from the team's `dependency-status-vocabulary`, a short preset list of values, one of which marks the dependency as blocked (claims: tracker-health-on-track-at-risk-off-track, raid-entry-owner-due-date-status, jira-flag-impediment, linear-blocked-by-flags, github-issue-dependencies-blocked-icon, status-vocabularies-vary)

10. **track-dependency-availability-and-status** (RFC keyword SHOULD):

   > **track-dependency-availability-and-status**: A team SHOULD keep tracking each dependency's status throughout the project lifecycle (claims: manage-dependencies-throughout-lifecycle, raid-entry-owner-due-date-status, tracker-health-on-track-at-risk-off-track)

11. **review-dependencies-at-regular-points** (RFC keyword SHOULD):

   > **review-dependencies-at-regular-points**: A team SHOULD review its dependencies at the regular points its `dependency-review-cadence` sets (claims: review-dependencies-regularly, kanban-guide-unblock-and-review, linear-update-reminders-and-staleness)

12. **stale-status-is-a-signal** (RFC keyword SHOULD):

   > **stale-status-is-a-signal**: A dependency whose status update is overdue SHOULD be treated as a sign that its record is stale, and its status reconciled before the record is relied on again (claim: linear-update-reminders-and-staleness)

13. **include-dependencies-in-status-reports** (RFC keyword SHOULD):

   > **include-dependencies-in-status-reports**: Dependencies SHOULD be included in the team's standard status reports (claim: communicate-dependency-changes)

14. **report-dependency-changes** (RFC keyword SHOULD):

   > **report-dependency-changes**: A change to a dependency SHOULD be pushed to the people it affects (claim: communicate-dependency-changes)


### Blocked dependencies

15. **flag-at-risk-or-blocked-dependencies** (RFC keyword SHOULD):

   > **flag-at-risk-or-blocked-dependencies**: A blocked or at-risk dependency, such as one a plan marks off track, SHOULD be flagged where everyone working on the affected work can see it, such as by a blocked-by link with a Blocked icon or flag on the board, a Jira Impediment flag, a red off-track or conflict marker on a plan, or a red mark on the blocked item (claims: github-issue-dependencies-blocked-icon, linear-blocked-by-flags, jira-flag-impediment, jira-plans-off-track-dependencies, azure-delivery-plans-dependency-conflicts, leopold-red-blocker-sticker-days-blocked)

16. **blocked-dependency-linked-to-affected-work** (RFC keyword SHOULD):

   > **blocked-dependency-linked-to-affected-work**: A blocked or at-risk dependency SHOULD be linked to the work it holds up, such as the issues, milestones and deliverables waiting on it, by a blocked-by or blocking link or a predecessor and successor link (claims: github-projects-define-blockers, github-issue-dependencies-blocked-icon, linear-blocked-by-flags, azure-delivery-plans-dependency-conflicts, threats-reviewed-against-milestones)

17. **record-blocker-reason** (RFC keyword SHOULD):

   > **record-blocker-reason**: A blocked dependency's record SHOULD give a brief reason why it is blocked (claims: leopold-red-blocker-sticker-days-blocked, jira-flag-impediment)

18. **count-days-dependency-blocked** (RFC keyword MAY):

   > **count-days-dependency-blocked**: A blocked dependency's record MAY count the days it has stayed blocked (claim: leopold-red-blocker-sticker-days-blocked)

19. **keep-resolved-dependency-blockers** (RFC keyword SHOULD):

   > **keep-resolved-dependency-blockers**: The records of a dependency's resolved blockers SHOULD be kept, not thrown away (claim: leopold-red-blocker-sticker-days-blocked)

20. **analyse-resolved-blockers** (RFC keyword MAY):

   > **analyse-resolved-blockers**: A team MAY cluster its resolved dependency blockers by internal and external causes, then by what they have in common, tallying their blocked days, to find which kinds of blocker recur and cost most (claim: cluster-blockers-internal-external)


### At-risk dependencies

21. **at-risk-dependency-logged-as-risk** (RFC keyword SHOULD):

   > **at-risk-dependency-logged-as-risk**: A dependency assessed as a risk to the project, or threatened such as by lateness, SHOULD be registered on the risk log and acknowledged as a source of risk with a management plan, such as mitigation or contingency (claims: at-risk-dependency-entered-as-risk, threats-reviewed-against-milestones)

22. **at-risk-dependency-reviewed-against-milestones** (RFC keyword SHOULD):

   > **at-risk-dependency-reviewed-against-milestones**: A dependency assessed as a risk to the project, or threatened such as by lateness, SHOULD be reviewed for its effect on the project's milestones and on the deliverables that wait on it (claim: threats-reviewed-against-milestones)


### Escalating and coordinating

23. **escalate-unresolved-blocked-dependency** (RFC keyword SHOULD):

   > **escalate-unresolved-blocked-dependency**: A blocked dependency the team cannot resolve locally SHOULD be escalated once it reaches the team's `blocked-dependency-escalation-threshold`, through a named forum or by exception, such as SAFe's ART Sync, the next management level as PRINCE2 escalates an exception, or the Scrum Master for an impediment (claims: safe-art-sync-escalation-point, prince2-manage-by-exception, scrum-guide-impediments, kanban-guide-unblock-and-review, prince2-tolerances-set-per-project)

24. **escalate-when-forecast-to-miss-need-by-date** (RFC keyword SHOULD):

   > **escalate-when-forecast-to-miss-need-by-date**: A dependency SHOULD be escalated as soon as it is forecast to miss its need-by date, such as when a plan or timeline marks it off track, in conflict or violated, rather than only once the date has passed (claims: prince2-manage-by-exception, azure-delivery-plans-dependency-conflicts, jira-plans-off-track-dependencies, linear-project-dependency-violated)

25. **coordinate-directly-with-the-other-team** (RFC keyword MAY):

   > **coordinate-directly-with-the-other-team**: A team MAY coordinate a dependency directly with the team it depends on, by talking to that team or by sending a scout to monitor the interface and report back (claim: less-just-talk-and-scouts)

26. **plan-for-late-dependency-delivery** (RFC keyword SHOULD):

   > **plan-for-late-dependency-delivery**: A team SHOULD plan for what another group delivers to it arriving late, broken or lacking important functionality, taking no dependency on that delivery until it is in a form the team can evaluate for utility and quality (claim: gunnerson-plan-for-late-dependency)


### Reducing dependencies

27. **reduce-dependencies-before-tracking** (RFC keyword SHOULD):

   > **reduce-dependencies-before-tracking**: Teams and their technical architecture SHOULD be organised to minimise the dependencies between teams before the dependencies that remain are tracked, so that each can complete its work without waiting on another (claims: reduce-dependencies-by-team-design, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance)

28. **rescope-to-remove-difficult-dependency** (RFC keyword MAY):

   > **rescope-to-remove-difficult-dependency**: In extreme circumstances, a project MAY be re-scoped to remove a difficult dependency, for example by bringing its delivery within the project's control (claim: rescope-to-remove-dependencies)


## The slots at the base commit (context, not rules)

Quoted verbatim from `cookbook/guidelines/planning/project-management/dependency-tracking/slots.md` at `acd6422c8de2c268565d6ffdaf21f51f24769036`:

> - `dependency-type-vocabulary`: the scheme a dependency's type is taken from, named by `dependency-has-type-and-status`; it takes one type scheme or a combination, such as internal, intra and external, inward and outward, mandatory and discretionary, finish-to-start and the other sequencing types, or the team's own list.
> - `dependency-status-vocabulary`: the short preset list a dependency's status is taken from, named by `dependency-status-values`; it takes a list that holds a value marking a dependency as blocked, such as a RAID log's Monitoring, In review, In progress and Blocked, the trackers' health set On track, At risk and Off track plus Blocked, Jira's single Impediment flag beside the item's own status, or the team's own list.
> - `dependency-review-cadence`: the regular points at which the team reviews its dependencies, named by `review-dependencies-at-regular-points`; it takes a set of events, such as status meetings, steering reviews, sprint planning and reviews, or the Daily Scrum, a fixed interval, continuous review, or a combination of these.
> - `blocked-dependency-escalation-threshold`: the point at which a blocked dependency the team cannot resolve locally is escalated, named by `escalate-unresolved-blocked-dependency`; it takes a tolerance, such as a number of days blocked or a deviation from the plan's dates, set per project or stage by those the team escalates to, a named forum's next meeting, such as an ART Sync, or a combination of these.
