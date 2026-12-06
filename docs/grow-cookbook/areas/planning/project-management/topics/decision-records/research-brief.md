# Research brief: decision-records

- **Area:** `planning/project-management`
- **Topic:** `decision-records` (existing topic, re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`: its 18 rules, all in its `rules` part, `cookbook/guidelines/planning/project-management/decision-records/rules.md`, are verified anew)
- **Artifact:** `cookbook/guidelines/planning/project-management/decision-records`
- **Base commit:** `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain software decision documentation; method practitioner sources and published templates).
- **Research bar:** How-to / troubleshooting, no escalation (owner approval 2026-11-24, Owner questions 1 and 4).
  Any metric claim (a review cadence, a task size or a schedule accuracy backed by a study or survey) takes the
  *Statistical* bar of `guidelines/researching/process/research-methodology-and-sources`: name the study, its
  sample, its measure and its result, and score it on that bar.

## The topic

How a team records a project or architecture decision: its context, the alternatives weighed, the rationale, who decided and when, where the record lives so it is found, and how a later decision supersedes, amends or deprecates an earlier one.

The cookbook states general practice for any delivery team, not projectteam's: projectteam's `.dev-team-project/`
paths, its file formats and its specialist names stay in projectteam and are not researched.

**Not this topic's:**

- `cookbook/guidelines/planning/data/datastore-selection` requires one decision to be recorded ("whether the chosen store and its one-line justification are recorded in an ADR or the plan", `must-record-the-store-and-its-justification`). This topic rules how any decision record is written, found and superseded; it cites datastore-selection and does not restate it.
- `cookbook/guidelines/planning/networking/api-style-selection` and `cookbook/guidelines/planning/data/cqrs-and-event-sourcing` rule one technical choice each; they are not this topic's.
- The general linking convention between project records is `project-record-linking`'s; this topic researches only supersession links between decisions and what a decision record itself carries.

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

1. Best practice: how should a team record a decision: its context, the alternatives weighed, the rationale, who decided and when, and where the record lives so it can be found?
2. Known solutions: how do Michael Nygard's ADR, MADR, Y-statements, RFC processes and decision logs in issue trackers compare, and what tools (adr-tools, log4brains) keep them?
3. Platform guidelines: what do the published ADR guidance of AWS, Microsoft (Azure Well-Architected), Google Cloud and the UK Government Digital Service say about recording and governing decisions?
4. The expert's view: what do architects and practitioners say teams get wrong with decision records (no alternatives, written after the fact, never read, never superseded), and what to do instead?
5. **Decision supersession**: find how ADR practice marks a decision superseded, amended or deprecated, and state how a new decision that contradicts an earlier one acknowledges and links it.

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
  `decision-records (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/decision-records/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above (the plan's Missing subjects) owes at least one `new` verdict, unless a listed rule already
  covers it.
- `open_questions` holds exactly the `split` verdicts' questions and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/planning/project-management/decision-records/rules.md` at the cookbook base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, as a claim to
check, never as a source. Each rule's name is its own `**name**`, fixed from here on; the verdicts key on it.
A rule's trailing `(claim: ...)` names a citation into the research this re-run replaces: it is part of the
quoted text, not evidence.

1. **record-decisions-with-full-context** (RFC keyword SHOULD):

   > **record-decisions-with-full-context**: A decision record SHOULD state the context that forced the decision, the forces at play, alongside the decision itself and its consequences; these three are the minimum a record holds. (claim: record-context-of-decision)

2. **capture-rationale-alternatives-and-decider** (RFC keyword SHOULD):

   > **capture-rationale-alternatives-and-decider**: A decision record SHOULD give the reason for the decision, not only the decision, since a record without its justification loses its value when circumstances change. (claim: record-rationale-justification)

3. **decision-has-rationale-and-decider** (RFC keyword SHOULD):

   > **decision-has-rationale-and-decider**: A decision record SHOULD name who made the decision, as MADR's decision-makers field, the PEP-Delegate header and DACI's Approver do, so the decision-makers are accountable for enforcing it. (claims: record-who-decided, zimmermann-identify-decision-makers)

4. **alternatives-are-recorded** (RFC keyword SHOULD):

   > **alternatives-are-recorded**: A decision record SHOULD list the options that were considered and ruled out, with why each was not chosen. (claims: record-alternatives-considered, proposal-processes-record-alternatives)

5. **no-dummy-alternatives** (RFC keyword SHOULD):

   > **no-dummy-alternatives**: A decision record SHOULD NOT list a made-up option that does not work in the given context, presented to make the preferred option shine and to give the impression that several alternatives were evaluated. (claim: zimmermann-dummy-alternative-and-sprint)

6. **record-consequences-good-and-bad** (RFC keyword SHOULD):

   > **record-consequences-good-and-bad**: A decision record SHOULD list all the decision's consequences, the costs as well as the benefits, and SHOULD NOT hide them or justify the decision with pros only. (claims: record-consequences-good-and-bad, zimmermann-anti-patterns)

7. **record-decision-date** (RFC keyword SHOULD):

   > **record-decision-date**: A decision record SHOULD carry the date the decision was made or last updated. (claim: record-decision-date)

8. **record-status-lifecycle** (RFC keyword SHOULD):

   > **record-status-lifecycle**: A decision record SHOULD carry a status, such as proposed while under discussion, accepted once the team accepts it, or superseded once it is replaced; MADR adds rejected and deprecated. (claim: status-lifecycle)

9. **one-decision-per-short-record** (RFC keyword SHOULD):

   > **one-decision-per-short-record**: A decision record SHOULD hold one decision and be kept short, a couple of pages at most, rather than growing into multi-page architecture documentation. (claims: one-decision-short-record, zimmermann-mega-adr)

10. **record-significant-decisions-only** (RFC keyword SHOULD):

   > **record-significant-decisions-only**: A team SHOULD write a record for each decision of significant impact, a choice that affects the system's structure or key quality attributes or is difficult to reverse, and not for every choice; each team agrees what counts as significant. (claim: record-significant-decisions)

11. **record-rejected-proposals** (RFC keyword SHOULD):

   > **record-rejected-proposals**: A proposal that is rejected SHOULD still be recorded, with the reason for the rejection, so the same question is not reopened. (claim: record-rejected-decisions)

12. **record-confidence-level** (RFC keyword MAY):

   > **record-confidence-level**: A decision record MAY state the confidence level of the decision and the changes in context that would trigger the team to re-evaluate it. (claim: record-confidence-level)

13. **decisions-findable-and-linked** (RFC keyword SHOULD):

   > **decisions-findable-and-linked**: A decision log SHOULD be stored openly, where everyone the decisions affect can find it, and in a store that keeps a history of what was changed, who by and when. (claims: store-openly-findable, store-with-the-code)

14. **decision-links-to-its-work** (RFC keyword SHOULD):

   > **decision-links-to-its-work**: A decision record SHOULD be linked to the work it affects: the issues that carry it out and the code review that checks changes against it. (claims: link-decisions-to-work, github-issue-pr-linking)

15. **acknowledge-contradicted-decisions** (RFC keyword MUST):

   > **acknowledge-contradicted-decisions**: A decision that changes or reverses an earlier recorded decision MUST acknowledge the change: it is written as a new record that names the earlier decision, and the earlier record is marked superseded, so no decision contradicts an earlier one unknowingly. (claims: supersede-and-link, records-prevent-relitigation, cloud-providers-agree-on-supersession)

16. **supersede-never-edit-accepted-records** (RFC keyword SHOULD):

   > **supersede-never-edit-accepted-records**: An accepted decision record SHOULD NOT be edited to change its decision; a changed decision is proposed as a new record that, once accepted, supersedes the old one, whose status alone is updated to point to it. (claims: accepted-records-immutable, adr-tools-supersede-command, clarifications-may-amend)

17. **supersession-links-both-ways** (RFC keyword SHOULD):

   > **supersession-links-both-ways**: When one record supersedes another, the superseded record's status SHOULD link to the record that replaces it. (claims: supersede-and-link, supersession-header-fields, gds-way-supersede-must)

18. **backfill-undocumented-decisions** (RFC keyword MAY):

   > **backfill-undocumented-decisions**: When a decision log is started for an existing system, decisions already made but never written down MAY be recorded retroactively, where the data on them is available. (claim: backfill-undocumented)
