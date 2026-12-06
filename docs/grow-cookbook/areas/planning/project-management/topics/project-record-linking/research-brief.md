# Research brief: project-record-linking

- **Area:** `planning/project-management`
- **Topic:** `project-record-linking` (existing topic, re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`: its 15 rules, all in its `rules` part, `cookbook/guidelines/planning/project-management/project-record-linking/rules.md`, are verified anew)
- **Artifact:** `cookbook/guidelines/planning/project-management/project-record-linking`
- **Base commit:** `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain traceability between project records; method standards bodies, tool documentation and practitioner sources).
- **Research bar:** How-to / troubleshooting, no escalation (owner approval 2026-11-24, Owner questions 1 and 4).
  Any metric claim (a review cadence, a task size or a schedule accuracy backed by a study or survey) takes the
  *Statistical* bar of `guidelines/researching/process/research-methodology-and-sources`: name the study, its
  sample, its measure and its result, and score it on that bar.

## The topic

How a delivery team's project records (risks, decisions, dependencies, issues, milestones, tasks) reference each other and the findings that raised them: which record carries each link, which links are two-way, how a link names its target so it stays valid when the target moves or closes, and how links are checked for dangling targets.

The cookbook states general practice for any delivery team, not projectteam's: projectteam's `.dev-team-project/`
paths, its file formats and its specialist names stay in projectteam and are not researched.

**Not this topic's:**

- The record-specific fields stay with their host topics, researched there: decision supersession (`decision-records`), issue resolution traceability (`issue-tracking`), blocked milestone accounting (`milestone-scheduling`) and task blocker naming (`task-breakdown`), and the risk and dependency records' own fields (`risk-tracking`, `dependency-tracking`). This topic researches the linking convention those records share: identifiers, link direction, link types, and checking for dangling links.
- Requirements traceability in safety or regulated engineering (DO-178C, ISO 26262) is context only: research it only for what it says about link direction and dangling-link checking that applies to project records.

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

1. Best practice: how should a delivery team link its project records (risks, decisions, dependencies, issues, milestones, tasks) to each other and to the findings that raised them: which record carries each link, which links are two-way, and how a record is identified so a link stays valid when the record moves or closes?
2. Known solutions: how do RAID logs, traceability matrices, ADR links, and the linked-issue, sub-issue, relation and dependency fields of GitHub Issues and Projects, Jira and Linear compare for keeping links between records findable?
3. Platform guidelines: what do the PMBOK Guide, ISO 21502, PRINCE2's registers and logs, and the trackers' own documentation say about cross-referencing risks, issues, decisions and the plan?
4. The expert's view: what do delivery leads and traceability practitioners say teams get wrong with links between records (one-way links, links to closed or deleted records, records findable from none of the others), and what to do instead?
5. **Cross-artifact linking**: find how practitioners and trackers keep each project record findable from the records it touches, and state which links each record type carries (a blocked milestone to its issue or risk, a task to its milestone and blocker, a superseding decision to the one it supersedes, a resolved issue to its resolution), how a link names its target, and how links are checked for dangling targets. The record-specific fields stay at their hosts (**Decision supersession**, **Issue resolution traceability**, **Blocked milestone accounting**, **Task blocker naming**); this topic rules the linking convention they share.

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
  `project-record-linking (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/project-record-linking/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above (the plan's Missing subjects) owes at least one `new` verdict, unless a listed rule already
  covers it.
- `open_questions` holds exactly the `split` verdicts' questions and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/planning/project-management/project-record-linking/rules.md` at the cookbook base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, as a claim to
check, never as a source. Each rule's name is its own `**name**`, fixed from here on; the verdicts key on it.
A rule's trailing `(claim: ...)` names a citation into the research this re-run replaces: it is part of the
quoted text, not evidence.

### Identifying records

1. **record-has-unique-stable-id** (RFC keyword SHOULD):

   > **record-has-unique-stable-id**: Each project record SHOULD have an identifier that is unique among the project's records, so it can be tracked and referenced. (claims: pg-prince2-unique-identifiers, bp-ids-never-reused, ks-jira-key-names-target)

2. **id-never-reused-or-renamed** (RFC keyword SHOULD):

   > **id-never-reused-or-renamed**: A record's identifier SHOULD NOT be reused for another record, and SHOULD keep naming the same record when the record moves; where a move gives the record a new identifier, the old one SHOULD still lead to the record. (claims: bp-ids-never-reused, pg-moved-records-keep-old-names)

3. **identifier-carries-no-status** (RFC keyword SHOULD):

   > **identifier-carries-no-status**: A record's identifier SHOULD NOT encode anything that changes over the record's life, such as its status. (claim: bp-identifier-carries-no-status)

### Writing links

4. **link-names-target-by-id** (RFC keyword SHOULD):

   > **link-names-target-by-id**: A link from one record to another SHOULD name its target by the target's identifier. (claims: ks-github-autolink-backlink, ks-jira-key-names-target, ks-backlinks-computed)

5. **typed-links-with-both-readings** (RFC keyword SHOULD):

   > **typed-links-with-both-readings**: A link SHOULD carry a type, such as relates to, blocks or duplicates, with a reading for each direction, such as "blocks" from one record and "is blocked by" from the other. (claims: ks-jira-typed-links-two-descriptions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-backlinks-computed)

6. **two-way-link-recorded-once-shown-both-ways** (RFC keyword SHOULD):

   > **two-way-link-recorded-once-shown-both-ways**: A two-way relationship between two records SHOULD be one relationship that is shown from both records, each in its own reading, and removing it SHOULD remove it from both. (claims: ks-two-way-link-recorded-once, ks-github-autolink-backlink, ks-github-dependencies-both-directions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-adr-tools-reverse-link, ks-backlinks-computed, bp-bidirectional-traceability)

7. **link-instead-of-copy** (RFC keyword SHOULD):

   > **link-instead-of-copy**: A record SHOULD link to the record that holds a piece of information rather than copy that information, so the project keeps a single source of truth. (claim: pg-github-single-source-and-blockers)

### Which record carries which link

8. **blocked-record-names-its-blocker** (RFC keyword SHOULD):

   > **blocked-record-names-its-blocker**: A record whose work is blocked SHOULD state which record blocks it, by a blocked-by link to that record. (claims: pg-github-single-source-and-blockers, ks-github-dependencies-both-directions, ks-linear-relations, ks-gitlab-bidirectional-links)

9. **child-record-carries-parent-link** (RFC keyword MAY):

   > **child-record-carries-parent-link**: Where a record is part of a larger one, such as a sub-issue under its parent issue, work under a milestone, or the change that resolves an issue, the link between them MAY be carried on the smaller record. (claims: ks-github-sub-issues-and-milestones, ks-github-closing-keywords)

10. **superseding-record-links-both-ways** (RFC keyword SHOULD):

   > **superseding-record-links-both-ways**: A record that supersedes another SHOULD link to the record it replaces, and the replaced record SHOULD be marked superseded, with a link to its replacement. (claims: bp-supersede-and-link-both, ks-adr-tools-reverse-link, ev-supersede-not-edit-debated, ev-unrecorded-decisions-contradicted)

11. **realised-risk-links-to-its-issue** (RFC keyword MAY):

   > **realised-risk-links-to-its-issue**: When a risk materialises and becomes an issue, the issue and the risk it came from MAY be linked, so the connection between them is kept. (claims: bp-risk-realised-links-issue, pg-prince2-integrated-register)

### Keeping links valid

12. **close-or-supersede-never-delete** (RFC keyword SHOULD):

   > **close-or-supersede-never-delete**: A record that is no longer current SHOULD be closed or marked superseded rather than deleted, so the links to it keep leading to it. (claims: pg-deleted-record-breaks-links, ks-linear-relations, bp-supersede-and-link-both)

13. **check-links-for-dangling-targets** (RFC keyword SHOULD):

   > **check-links-for-dangling-targets**: The project's links SHOULD be checked for any link whose identifier names no existing record, and each such link SHOULD be reported. (claims: ks-dangling-link-checks, pg-deleted-record-breaks-links, ev-missing-links-impede)

14. **mark-changed-links-suspect** (RFC keyword MAY):

   > **mark-changed-links-suspect**: A link check MAY mark a link suspect when the record at either end changes, or when the link is new, so the link is checked again before it is trusted. (claim: ks-suspect-links)

15. **report-unlinked-records** (RFC keyword MAY):

   > **report-unlinked-records**: A link check MAY report a record that has no links to or from any other record. (claims: ks-dangling-link-checks, ks-traceability-matrix, ev-missing-links-impede)
