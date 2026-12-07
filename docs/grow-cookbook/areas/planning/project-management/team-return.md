# Team return: planning/project-management

Rules the research could not support (rule 3 of `rule-ownership-and-strength`). Each has left the
cookbook and returns, word for word, to the team that wrote it, as that team's own policy. A slot's
old value returns as the team's setting of that slot (rule 4). Written by `team_return.py`; never
edited by hand.

## issue-tracking — `guidelines/planning/project-management/issue-tracking`

- **critical-issue-owned-or-escalated** (slot `critical-issue-assignment-time`, the team's setting): "**critical-issue-owned-or-escalated**: A critical issue SHOULD be assigned to one owner within a short, stated time (Mozilla assigns S1 bugs within two business days) or else be escalated, so that it is never left without an owner. (claims: escalate-critical-full-attention, critical-notifies-beyond-assignee, issue-has-one-owner)"
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/issue-tracking/rules.md`
- **define-issue-severity-levels** (slot `issue-severity-scale`, the team's setting): "**define-issue-severity-levels**: A project SHOULD define a small severity scale whose levels are described by user impact, data loss and whether a workaround exists, judged by impact alone, so that being a regression neither raises nor lowers an issue's level. (claims: severity-levels-defined, regression-not-severity)"
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/issue-tracking/rules.md`
- **flag-stale-issues** (slot `stale-issue-age`, the team's setting): "**flag-stale-issues**: An issue that goes a set time without activity MAY be flagged as stale, as Kubernetes does after 90 days, so that it does not age unnoticed. (claims: stale-issues-flagged, kanban-active-management)"
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/issue-tracking/rules.md`
- **triage-new-issues-promptly** (slot `triage-time-limit`, the team's setting): "**triage-new-issues-promptly**: A new issue SHOULD be triaged within a stated time, Mozilla's being one week, and until then be visibly marked or held apart as awaiting triage. (claims: triage-within-time-bound, untriaged-is-visible)"
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/issue-tracking/rules.md`

## milestone-scheduling — `guidelines/planning/project-management/milestone-scheduling`

- **check-chains-by-topological-sort** (slot `cycle-check-method`, the team's setting): "**check-chains-by-topological-sort**: A milestone plan's dependency chains SHOULD be checked for cycles by a topological sort of the dependency links exported from the tracker, a sort that completes only when the links hold no cycle. (claims: topological-order-iff-acyclic, assess-network-for-circular-logic, jira-cyclic-links-detected-after, ms-project-refuses-circular-dependency)"
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/milestone-scheduling/rules.md`

## task-breakdown — `guidelines/planning/project-management/task-breakdown`

- **task-milestone-must-exist** (unsupported): "**task-milestone-must-exist**: A todo's milestone MUST pass this check: no todo is assigned to a nonexistent milestone (claim: task-milestone-must-exist-prior)"
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/task-breakdown/rules.md`
