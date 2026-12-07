# Routing: issue-tracking

The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **issue-has-severity-and-status** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Severity is required of defects only: tasks and enhancements may carry no severity at all. (Mozilla (Firefox Source Docs); claim `task-may-have-no-severity`)
  - from: Triage sets a severity on every defect, so that no critical defect is missed. (Mozilla (Firefox Source Docs); GitLab Inc.; claim `triage-sets-severity-on-every-defect`)
  - from: Trackers move each issue through a defined set of statuses from backlog to a closed state. (GitHub Docs; Linear; Google (Google Issue Tracker); claim `tracker-status-workflows`)

## Leave out

none

## Slots

- **triage-new-issues-promptly** (slot `triage-time-limit`): declare `triage-time-limit` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Mozilla assesses new bugs daily and expects every new bug to be triaged, or under active investigation, within one week of filing. (Mozilla (Firefox Source Docs); claim `triage-within-time-bound`)
  - from: An issue awaiting triage is visibly marked as such, by a label or by an unset default value that triagers look for. (Kubernetes project; Mozilla (MozillaWiki); claim `untriaged-is-visible`)
  - the old value, which returns as the team's setting: "**triage-new-issues-promptly**: A new issue SHOULD be triaged within a stated time, Mozilla's being one week, and until then be visibly marked or held apart as awaiting triage. (claims: triage-within-time-bound, untriaged-is-visible)"
- **define-issue-severity-levels** (slot `issue-severity-scale`): declare `issue-severity-scale` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Projects define a small severity scale of about four levels, each described by user impact, data loss and whether a workaround exists; the levels and their wording differ by project. (Mozilla (MozillaWiki); GitLab Inc.; claim `severity-levels-defined`)
  - from: PRINCE2 leaves the severity scale to each project's issue management approach, giving a 1 to 5 scale or minor to critical as examples. (prince2.wiki; claim `prince2-severity-scale`)
  - from: Issue severity is defined separately from production-incident severity. (GitLab Inc.; claim `issue-severity-apart-from-incident-severity`)
  - the old value, which returns as the team's setting: "**define-issue-severity-levels**: A project SHOULD define a small severity scale whose levels are described by user impact, data loss and whether a workaround exists, judged by impact alone, so that being a regression neither raises nor lowers an issue's level. (claims: severity-levels-defined, regression-not-severity)"
- **flag-stale-issues** (slot `stale-issue-age`): declare `stale-issue-age` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Issues without activity for a set time are flagged as stale or stalled, and closed if nothing changes; the time differs by project. (Kubernetes project; Mozilla (Firefox Source Docs); claim `stale-issues-flagged`)
  - from: Trackers and their bots close issues that see no activity for a set period. (Linear; Kubernetes project; claim `stale-auto-close`)
  - the old value, which returns as the team's setting: "**flag-stale-issues**: An issue that goes a set time without activity MAY be flagged as stale, as Kubernetes does after 90 days, so that it does not age unnoticed. (claims: stale-issues-flagged, kanban-active-management)"
- **critical-issue-owned-or-escalated** (slot `critical-issue-assignment-time`): declare `critical-issue-assignment-time` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The most severe issues get the immediate attention of everyone who can help and are assigned quickly. (Mozilla (Firefox Source Docs); Kubernetes project; claim `escalate-critical-full-attention`)
  - from: Linear attaches a time limit to an issue by its priority (24 hours for urgent, a week for high) and notifies subscribers before and when it is breached. (Linear; claim `linear-sla-by-priority`)
  - from: GitLab ties each severity to a completion target (its severity 1 bugs within the current release, its infrastructure severity 1 within a week); the targets are its own. (GitLab Inc.; claim `severity-sets-resolution-target`)
  - the old value, which returns as the team's setting: "**critical-issue-owned-or-escalated**: A critical issue SHOULD be assigned to one owner within a short, stated time (Mozilla assigns S1 bugs within two business days) or else be escalated, so that it is never left without an owner. (claims: escalate-critical-full-attention, critical-notifies-beyond-assignee, issue-has-one-owner)"

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
