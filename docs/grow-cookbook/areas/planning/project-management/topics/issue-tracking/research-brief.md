# Research brief: issue-tracking

- **Area:** `planning/project-management`
- **Topic:** `issue-tracking` (existing topic, re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`: its 29 rules, all in its `rules` part, `cookbook/guidelines/planning/project-management/issue-tracking/rules.md`, are verified anew)
- **Artifact:** `cookbook/guidelines/planning/project-management/issue-tracking`
- **Base commit:** `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain issue triage and resolution; method standards bodies, tool documentation and practitioner sources).
- **Research bar:** How-to / troubleshooting, no escalation (owner approval 2026-11-24, Owner questions 1 and 4).
  Any metric claim (a review cadence, a task size or a schedule accuracy backed by a study or survey) takes the
  *Statistical* bar of `guidelines/researching/process/research-methodology-and-sources`: name the study, its
  sample, its measure and its result, and score it on that bar.

## The topic

How a team identifies, triages and tracks project issues to resolution: what an issue records, its severity (kept apart from priority), its status and owner, who triages it, when and to whom a critical issue is escalated, and what a resolved issue records about what resolved it.

The cookbook states general practice for any delivery team, not projectteam's: projectteam's `.dev-team-project/`
paths, its file formats and its specialist names stay in projectteam and are not researched.

**Not this topic's:**

- Production incidents and their severity tiers are `cookbook/guidelines/shipping/incident-response`'s ("Run production incidents with defined command roles and severity tiers"); this topic cites it where an issue is a production incident and does not restate it.
- Security vulnerability triage is `cookbook/guidelines/reviewing/security/vulnerability-prioritization`'s ("Triage CVEs by exploitability ... not raw CVSS"); this topic cites it for security issues.
- Risks that have not happened are `risk-tracking`'s; the general linking convention between records is `project-record-linking`'s.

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

1. Best practice: how should a team identify, triage and track project issues to resolution: what an issue records, who triages it, and how it links to the findings that raised it?
2. Known solutions: how do the triage workflows and fields of GitHub Issues, Jira and Linear compare (labels, severity, priority, states), and how does issue triage differ from incident and vulnerability triage?
3. Platform guidelines: what do the PMBOK Guide's issue log, ITIL 4's problem management and the issue-tracker vendors' own triage guides say about severity, priority and resolution?
4. The expert's view: what do triage practitioners say teams get wrong with issue trackers (everything critical, severity confused with priority, issues closed with no resolution), and what to do instead?
5. **Issue severity levels**: find the severity scales standards and trackers use and how severity differs from priority, and state the severity levels a project issue carries and what each means.
6. **Issue escalation path**: find when and to whom practitioners escalate an issue, and state the escalation rule for a critical issue.
7. **Issue resolution traceability**: find what a closed issue records in tracker practice (the resolution, the change or decision that resolved it), and state what a resolved issue references.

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
  `issue-tracking (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/issue-tracking/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above (the plan's Missing subjects) owes at least one `new` verdict, unless a listed rule already
  covers it.
- `open_questions` holds exactly the `split` verdicts' questions and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/planning/project-management/issue-tracking/rules.md` at the cookbook base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, as a claim to
check, never as a source. Each rule's name is its own `**name**`, fixed from here on; the verdicts key on it.
A rule's trailing `(claim: ...)` names a citation into the research this re-run replaces: it is part of the
quoted text, not evidence.

### Recording issues

1. **one-tracker-everyone-uses** (RFC keyword SHOULD):

   > **one-tracker-everyone-uses**: Every project, whatever its size, SHOULD keep its issues in one tracker or issue log that everyone on the team uses, with filing kept light enough that people do not go around it. (claims: bug-database-everyone-uses, pmbok-issue-log)

2. **issue-covers-more-than-defects** (RFC keyword MAY):

   > **issue-covers-more-than-defects**: The tracker MAY hold as an issue anything that could affect the project, not only a defect: a problem, a concern, an opportunity, a request for change, something off-specification or a matter not yet settled, raised by any stakeholder. (claims: prince2-issue-broad, pmbok-issue-log)

3. **issue-records-minimum-fields** (RFC keyword SHOULD):

   > **issue-records-minimum-fields**: An issue record SHOULD carry at least a unique identifier, a description, a summary of its impact, its owner, its current status and its next steps or target date, and a defect's description SHOULD give the steps to reproduce it, what was expected and what was seen instead. (claims: issue-log-minimum-fields, spolsky-three-things)

4. **defect-has-severity-every-issue-has-status** (RFC keyword SHOULD):

   > **defect-has-severity-every-issue-has-status**: Every issue SHOULD carry a status, and every defect SHOULD carry a severity. (claims: triage-sets-severity-on-every-defect, status-tracks-to-resolution)

5. **issue-has-severity-and-status** (RFC keyword MUST):

   > **issue-has-severity-and-status**: This MUST hold: Every issue has severity and status (claim: issue-has-severity-and-status-prior)

6. **keep-priority-scale-small** (RFC keyword SHOULD):

   > **keep-priority-scale-small**: A tracker's fields and priority levels SHOULD be kept few, as Linear's five fixed priority values are, because extra fields and finer levels make issues harder to file and to rank for little return. (claims: avoid-extra-fields, linear-priority-five-levels)

7. **link-issues-to-findings** (RFC keyword SHOULD):

   > **link-issues-to-findings**: A team SHOULD do this: link issues to specialist findings when applicable (claim: link-issues-to-findings-prior)

### Triage

8. **identify-assess-severity-and-triage** (RFC keyword SHOULD):

   > **identify-assess-severity-and-triage**: Each new issue SHOULD be triaged: identified, categorized by kind and owning area, assessed for severity by its impact, prioritized, and decided on whether, when and by whom it is worked. (claims: triage-identifies-categorizes-prioritizes, severity-describes-impact, triage-sets-severity-on-every-defect, linear-triage-inbox)

9. **triage-has-a-named-owner** (RFC keyword SHOULD):

   > **triage-has-a-named-owner**: Someone SHOULD be explicitly responsible for triaging new issues, a named person or a rotation, so that every new issue is seen and prioritized. (claim: triage-has-named-owner)

10. **triage-new-issues-promptly** (RFC keyword SHOULD):

   > **triage-new-issues-promptly**: A new issue SHOULD be triaged within a stated time, Mozilla's being one week, and until then be visibly marked or held apart as awaiting triage. (claims: triage-within-time-bound, untriaged-is-visible)

11. **every-issue-has-one-owner** (RFC keyword SHOULD):

   > **every-issue-has-one-owner**: Each issue SHOULD be assigned to exactly one owner once it is triaged, and stay owned by one person until it is closed. (claim: issue-has-one-owner)

### Severity

12. **severity-kept-apart-from-priority** (RFC keyword SHOULD):

   > **severity-kept-apart-from-priority**: An issue's severity (its impact) and its priority (the order in which it is fixed) SHOULD be kept in separate fields, because one field for both conflates impact with scheduling. (claims: severity-separate-from-priority, mozilla-bugzilla-severity-priority-fields, google-issue-tracker-priority-and-severity, jira-priority-conflates-severity)

13. **define-issue-severity-levels** (RFC keyword SHOULD):

   > **define-issue-severity-levels**: A project SHOULD define a small severity scale whose levels are described by user impact, data loss and whether a workaround exists, judged by impact alone, so that being a regression neither raises nor lowers an issue's level. (claims: severity-levels-defined, regression-not-severity)

14. **severity-set-by-assessor-not-reporter** (RFC keyword SHOULD):

   > **severity-set-by-assessor-not-reporter**: An issue's severity SHOULD be set by those who assess the issue, not by the person who filed it, because people filing issues inflate the priority of their own. (claim: priority-inflation)

15. **severity-change-needs-rationale** (RFC keyword MAY):

   > **severity-change-needs-rationale**: A project MAY require each change to an issue's severity to carry a comment giving the reason for it. (claim: severity-change-needs-rationale)

### Tracking and escalation

16. **track-resolution-status** (RFC keyword SHOULD):

   > **track-resolution-status**: An issue's status SHOULD move through a defined workflow from open to a closed state, and the issue SHOULD be actively managed on the way, its blockers removed. (claims: status-tracks-to-resolution, scrum-impediments-removed, kanban-active-management)

17. **flag-stale-issues** (RFC keyword MAY):

   > **flag-stale-issues**: An issue that goes a set time without activity MAY be flagged as stale, as Kubernetes does after 90 days, so that it does not age unnoticed. (claims: stale-issues-flagged, kanban-active-management)

18. **escalate-critical-issues** (RFC keyword SHOULD):

   > **escalate-critical-issues**: An issue at the most severe level SHOULD get the immediate attention of anyone who can reasonably help, and a notice beyond the triage queue, as Mozilla notifies Release Management of its S1 and S2 bugs. (claims: escalate-critical-full-attention, critical-notifies-beyond-assignee)

19. **critical-issue-owned-or-escalated** (RFC keyword SHOULD):

   > **critical-issue-owned-or-escalated**: A critical issue SHOULD be assigned to one owner within a short, stated time (Mozilla assigns S1 bugs within two business days) or else be escalated, so that it is never left without an owner. (claims: escalate-critical-full-attention, critical-notifies-beyond-assignee, issue-has-one-owner)

20. **escalation-path-documented** (RFC keyword SHOULD):

   > **escalation-path-documented**: A project SHOULD agree on its escalation process and write it down as part of planning how it will manage issues. (claim: escalation-procedure-documented)

21. **escalate-unresolved-after-time-limit** (RFC keyword SHOULD):

   > **escalate-unresolved-after-time-limit**: An issue that stays unresolved past an agreed time, which trackers tie to its priority, SHOULD be escalated by the agreed escalation procedure. (claim: escalate-unresolved-after-time)

### Resolving issues

22. **resolved-issue-references-resolution** (RFC keyword SHOULD):

   > **resolved-issue-references-resolution**: When an issue is resolved, how it was resolved SHOULD be recorded on the issue itself, so that no closed issue reads as unresolved. (claims: record-resolution, jira-resolution-field-unresolved)

23. **record-resolution-reason** (RFC keyword SHOULD):

   > **record-resolution-reason**: A closed issue SHOULD record why it closed as one reason from a fixed set, such as fixed, won't fix, duplicate, cannot reproduce, by design or, for an ITIL problem with a documented root cause and workaround, known error. (claims: resolution-reason-from-fixed-set, itil-known-error)

24. **link-fix-change-to-issue** (RFC keyword SHOULD):

   > **link-fix-change-to-issue**: The change that fixes an issue SHOULD be linked to the issue, as a GitHub pull request or commit with a closing keyword, a Jira commit message carrying the issue key, or a Jira Service Management problem linked to its fixing change does. (claim: link-fix-to-issue)

25. **verify-resolution-before-close** (RFC keyword SHOULD):

   > **verify-resolution-before-close**: A fix SHOULD be confirmed, by the reporter, a named verifier or a test, before the issue is closed. (claim: verify-resolution)

26. **communicate-resolution-to-stakeholders** (RFC keyword MAY):

   > **communicate-resolution-to-stakeholders**: Once an issue is resolved, its stakeholders MAY be told how it was resolved. (claim: communicate-resolution)

### Closing without a fix

27. **close-duplicates-linking-canonical** (RFC keyword SHOULD):

   > **close-duplicates-linking-canonical**: A duplicate issue SHOULD be closed with a link to the original issue and its reporter told, since important issues are often filed again. (claims: close-duplicates-link-canonical, duplicates-refiled)

28. **close-unplanned-work-definitively** (RFC keyword SHOULD):

   > **close-unplanned-work-definitively**: Work the team will not do SHOULD be closed as not planned, with an honest explanation, rather than left open. (claim: close-not-planned-definitively)

29. **keep-closed-issues-as-history** (RFC keyword SHOULD):

   > **keep-closed-issues-as-history**: Closed issues SHOULD remain in the tracker as a historical record for lessons learned. (claim: keep-closed-as-history)
