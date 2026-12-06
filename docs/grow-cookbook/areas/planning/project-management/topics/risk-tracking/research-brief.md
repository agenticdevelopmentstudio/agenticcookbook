# Research brief: risk-tracking

- **Area:** `planning/project-management`
- **Topic:** `risk-tracking` (existing topic, re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`: its 30 rules, all in its `rules` part, `cookbook/guidelines/planning/project-management/risk-tracking/rules.md`, are verified anew)
- **Artifact:** `cookbook/guidelines/planning/project-management/risk-tracking`
- **Base commit:** `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain project risk management; method standards bodies and practitioner sources).
- **Research bar:** How-to / troubleshooting, no escalation (owner approval 2026-11-24, Owner questions 1 and 4).
  Any metric claim (a review cadence, a task size or a schedule accuracy backed by a study or survey) takes the
  *Statistical* bar of `guidelines/researching/process/research-methodology-and-sources`: name the study, its
  sample, its measure and its result, and score it on that bar.

## The topic

How a delivery team identifies, records, reviews, responds to and closes project risks and open concerns: the risk register (or RAID log) and its fields, the owner and raiser of each risk, its review cadence, the response options and how one is chosen, and when a risk becomes an issue.

The cookbook states general practice for any delivery team, not projectteam's: projectteam's `.dev-team-project/`
paths, its file formats and its specialist names stay in projectteam and are not researched.

**Not this topic's:**

- Issues (a risk that has happened) are `issue-tracking`'s; this topic says when a risk becomes an issue and hands it over, and never rules issue severity or triage.
- How a risk links to milestones, tasks and other records in general is `project-record-linking`'s (the linking convention the record topics share); research here only what a risk record itself carries.
- Technical risks of one practice (backup-and-recovery, feature-flags, authorization) are their own guidelines' and have no bearing here.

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

1. Best practice: how should a delivery team identify, record and monitor project risks and open concerns: a risk register's fields (description, likelihood, impact, owner, status, raiser), its review, and when a risk becomes an issue?
2. Known solutions: how do RAID logs, risk registers, probability-impact matrices and the risk features of GitHub Projects, Jira and Linear compare for a small software team, and which fields does each keep?
3. Platform guidelines: what do ISO 31000, the PMBOK Guide's risk performance domain and PRINCE2's risk theme say about recording, owning, reviewing and closing a risk?
4. The expert's view: what do delivery leads and risk practitioners say teams get wrong with risk registers (stale entries, no owner, risks never closed, issues logged as risks), and what to do instead?
5. **Risk review cadence**: find how often standards and practitioners review open risks, who reviews them and what closes one, and state the review rule a register follows so no risk stays open without review.
6. **Risk response triage**: find the response options standards name (avoid, mitigate, transfer, accept, escalate, monitor) and how one is chosen, and state how a worker decides that a risk needs action now or is monitored.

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
  `risk-tracking (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/risk-tracking/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above (the plan's Missing subjects) owes at least one `new` verdict, unless a listed rule already
  covers it.
- `open_questions` holds exactly the `split` verdicts' questions and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/planning/project-management/risk-tracking/rules.md` at the cookbook base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, as a claim to
check, never as a source. Each rule's name is its own `**name**`, fixed from here on; the verdicts key on it.
A rule's trailing `(claim: ...)` names a citation into the research this re-run replaces: it is part of the
quoted text, not evidence.

### Recording a risk

1. **risk-identification-and-attention-flagging** (RFC keyword SHOULD):

   > **risk-identification-and-attention-flagging**: A team SHOULD identify the risks to its objectives, whether or not their sources are under its control. (claim: iso-identify-risks-whatever-their-source)

2. **surface-new-risks-continually** (RFC keyword SHOULD):

   > **surface-new-risks-continually**: A team SHOULD keep looking for new risks and impediments throughout the project, such as at its daily meeting. (claims: scrum-daily-identifies-impediments, pmbok8-monitoring-never-stops)

3. **record-risk-when-identified** (RFC keyword SHOULD):

   > **record-risk-when-identified**: Each risk SHOULD be entered in the register as soon as it is identified, whoever on the project or among its stakeholders raised it. (claim: prince2-capture-risks-when-identified)

4. **describe-risk-as-cause-event-effect** (RFC keyword SHOULD):

   > **describe-risk-as-cause-event-effect**: Each risk SHOULD be described in terms of its cause, the event that may happen and its effect. (claim: prince2-risk-description-cause-event-effect)

5. **no-duplicate-risk-entries** (RFC keyword SHOULD):

   > **no-duplicate-risk-entries**: Each risk entry SHOULD be specific and distinct from every other entry, not repeated in slightly different forms. (claim: ilx-vague-or-duplicated-risks)

6. **risk-uniquely-identified** (RFC keyword SHOULD):

   > **risk-uniquely-identified**: Each risk record SHOULD carry an identifier unique in the register. (claim: prince2-risk-refers-to-product)

7. **link-concerns-to-related-elements** (RFC keyword SHOULD):

   > **link-concerns-to-related-elements**: Each risk record SHOULD name the product or business process it concerns. (claims: prince2-risk-refers-to-product, orange-book-register-holds-owners-and-links)

### Status and history

8. **concern-has-status-and-raiser** (RFC keyword SHOULD):

   > **concern-has-status-and-raiser**: Each risk record SHOULD name its author, the person who raised it. (claim: prince2-risk-author-field)

9. **risk-has-active-or-closed-status** (RFC keyword SHOULD):

   > **risk-has-active-or-closed-status**: Each risk record SHOULD carry a status that shows whether the risk is active or closed. (claim: prince2-risk-status-field)

10. **status-shows-response-progress** (RFC keyword SHOULD):

   > **status-shows-response-progress**: Each risk's status SHOULD show whether its response actions are complete, ongoing or pending. (claims: prince2-status-shows-action-taken, ilx-current-status)

11. **keep-risk-status-history** (RFC keyword SHOULD):

   > **keep-risk-status-history**: The register SHOULD keep the history of each risk's status. (claim: prince2-register-records-status-and-history)

12. **record-risk-proximity** (RFC keyword SHOULD):

   > **record-risk-proximity**: Each risk record SHOULD state how soon its event is expected to happen, such as imminent, within the stage, within the project or beyond it. (claim: prince2-proximity-field)

### Ownership

13. **risk-has-single-named-owner** (RFC keyword SHOULD):

   > **risk-has-single-named-owner**: Each risk SHOULD have exactly one named owner, responsible for its management and escalation, a complex risk that spans parts of the organisation or delivery partners included. (claims: prince2-single-risk-owner, roam-single-owner, atlassian-risk-register-components, nao-lack-of-ownership, nao-clarity-of-ownership-complex-risks, ilx-lack-of-accountability, orange-book-first-line-ownership)

14. **owner-most-capable-of-managing** (RFC keyword SHOULD):

   > **owner-most-capable-of-managing**: A risk's owner SHOULD be the person most capable of managing it. (claim: prince2-owner-and-actionee-agreed)

15. **no-owner-holds-too-many-risks** (RFC keyword SHOULD):

   > **no-owner-holds-too-many-risks**: A team SHOULD NOT allocate too many risks to any one person. (claim: prince2-owner-and-actionee-agreed)

16. **risk-response-has-an-actionee** (RFC keyword SHOULD):

   > **risk-response-has-an-actionee**: Each risk response SHOULD name its actionee, the person or people who will carry it out. (claims: prince2-risk-actionee, iso-treatment-plan-names-responsible-and-timing, ilx-owner-and-actionee, pmbok8-unassigned-response-is-a-wish)

### Review

17. **no-concern-open-without-review** (RFC keyword SHOULD):

   > **no-concern-open-without-review**: Each open risk, a risk that no treatment can sufficiently reduce included, SHOULD be kept under ongoing review and revised as it changes. (claims: iso-untreatable-risk-kept-under-review, orange-book-regularly-reviewed, orange-book-continuous-monitoring, pmbok8-monitoring-never-stops)

18. **keep-register-up-to-date** (RFC keyword SHOULD):

   > **keep-register-up-to-date**: The risk register SHOULD be kept up to date. (claim: nao-registers-up-to-date)

19. **risk-review-cadence** (RFC keyword SHOULD):

   > **risk-review-cadence**: A team SHOULD plan when its risks are formally reviewed, with responsibility for the review clearly defined and the review built into its normal management flow, such as stage boundaries, progress reviews or team reviews. (claims: prince2-risk-timing-set-in-approach, iso-monitoring-planned-with-responsibilities, orange-book-risk-in-normal-management-flow, atlassian-regular-risk-meeting, nao-monthly-review-example, ilx-static-records, kanban-review-active-items-age)

20. **check-register-at-each-review** (RFC keyword SHOULD):

   > **check-register-at-each-review**: At each planned review, a team SHOULD check the register for new or revised risks. (claim: prince2-review-register-at-progress-reviews)

21. **flag-overdue-risk-reviews** (RFC keyword MAY):

   > **flag-overdue-risk-reviews**: A tracker MAY mark a record that is overdue for its update, so a stale entry is visible. (claim: linear-overdue-updates-flagged)

### Response and escalation

22. **distinguish-immediate-action-from-monitoring** (RFC keyword SHOULD):

   > **distinguish-immediate-action-from-monitoring**: A team SHOULD evaluate each risk against its agreed risk criteria to decide whether it needs definite action now or is watched, with any plan for a watched risk prepared now and carried out only if its trigger condition occurs. (claims: iso-evaluation-decides-action, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-contingent-responses-on-trigger)

23. **risk-response-triage** (RFC keyword SHOULD):

   > **risk-response-triage**: A team SHOULD choose each risk's response from a defined set of response options, such as avoiding, reducing, sharing or retaining the risk, preparing a contingent plan, or escalating it. (claims: iso-treatment-options, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-threat-responses-include-escalation, roam-four-categories)

24. **weigh-response-cost-against-benefit** (RFC keyword SHOULD):

   > **weigh-response-cost-against-benefit**: A team SHOULD choose a risk's response by weighing what it gains toward the objectives against its cost, effort and disadvantages. (claim: iso-select-treatment-by-cost-benefit)

25. **agree-escalation-criteria** (RFC keyword SHOULD):

   > **agree-escalation-criteria**: A team SHOULD agree clear criteria for when a risk is escalated. (claims: orange-book-timely-escalation, nao-escalation-criteria-immediate-action)

26. **escalate-risks-beyond-tolerance** (RFC keyword SHOULD):

   > **escalate-risks-beyond-tolerance**: A risk whose exposure exceeds or threatens the agreed tolerance SHOULD be escalated in good time rather than accepted. (claims: orange-book-timely-escalation, nao-escalation-criteria-immediate-action, prince2-escalate-when-tolerance-threatened, prince2-accept-not-beyond-tolerance, nao-monthly-review-example)

27. **risk-becomes-issue-when-it-happens** (RFC keyword SHOULD):

   > **risk-becomes-issue-when-it-happens**: A risk whose event has happened SHOULD be closed in the risk register and raised as an issue, which needs management action now. (claims: prince2-issue-is-event-that-happened, atlassian-raid-issues-need-immediate-attention, pmbok8-issue-already-happened, orange-book-contingency-if-risks-crystallise, prince2-risk-status-field)

### Tooling

28. **keep-risk-scoring-simple** (RFC keyword MAY):

   > **keep-risk-scoring-simple**: A team MAY score each risk simply, as its probability multiplied by its impact, rather than with a scoring model that needs excessive interpretation. (claims: atlassian-probability-times-impact, ilx-overly-complex-scoring)

29. **track-risks-in-the-team-tracker** (RFC keyword MAY):

   > **track-risks-in-the-team-tracker**: A team MAY keep its risk register in the tracker it already works in, as a custom issue type with structured fields such as impact or priority, or as part of an integrated log of risks, actions, decisions, assumptions and issues. (claims: prince2-register-formats, github-custom-issue-types, github-custom-issue-fields, iso-record-and-report-outcomes)

30. **flag-project-at-risk** (RFC keyword MAY):

   > **flag-project-at-risk**: A team MAY mark a project its risks threaten with a health indicator such as on track, at risk or off track. (claim: linear-health-at-risk)
