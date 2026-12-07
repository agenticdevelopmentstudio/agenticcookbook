# Routing: task-breakdown

The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **task-has-assignee-and-priority** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Cohn prefers delaying who works on a task until close to when the work begins, rather than allocating all tasks at sprint planning. (Mountain Goat Software; claim `assign-when-work-begins`)
  - from: Scrum.org: pre-assigning tasks undermines self-management and adaptability; let team members pull work when ready. (Scrum.org; claim `pre-assigning-undermines-self-management`)
  - from: Linear makes priority an optional property of an issue. (Linear Docs; claim `linear-priority-optional`)
  - from: Linear assigns each issue to a single person at a time, for clear ownership and responsibility. (Linear Docs; claim `single-accountable-owner`)
  - from: The Scrum Guide defines the Product Backlog as an ordered list. (scrumguides.org; claim `backlog-is-ordered`)
- **blocked-task-references-blocker** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GitHub's best practices recommend clearly defining which issues are blocked by, or blocking, other issues. (GitHub Docs; claim `github-define-blocked-by`)
  - from: Jira lets a comment be added when flagging a work item, to give the reason, as an option rather than a requirement. (Atlassian Support; claim `jira-flag-with-reason`)
  - from: Magennis and Leopold: a common technique is to put a brief reason on the blocked work ticket. (InfoQ; claim `blocker-note-states-reason`)

## Leave out

- **task-milestone-must-exist** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "**task-milestone-must-exist**: A todo's milestone MUST pass this check: no todo is assigned to a nonexistent milestone (claim: task-milestone-must-exist-prior)"

## Slots

none

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
