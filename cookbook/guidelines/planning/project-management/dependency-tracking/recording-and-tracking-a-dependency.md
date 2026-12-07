
This section is informative: it shows one way to keep the rules, not a required method.

1. In planning, work through what the plan waits on with the people who plan and engineer the work and with the other teams involved. SAFe's PI Planning does this across a release train, and its planning board shows feature delivery dates against their dependencies.
2. Write each dependency as a statement, in the APM form: "We are dependent on X to deliver Y on date Z in order for us to deliver AA". Agree the date with X, including whether X has the resources to meet it, and have X sign off the commitments.
3. Record the dependency in the one place the team already reads, such as its tracker's blocked-by and blocking links or a dependency log, with its type from the team's `dependency-type-vocabulary`, its source, specification, timeline, owner and need-by date.
4. Set its status from the team's `dependency-status-vocabulary`, and review the dependencies at the points the team's `dependency-review-cadence` names. A missed status update is itself worth flagging.
5. When one is blocked, flag it where the team sees it, link it to the work it holds up, note why, and count the days it stays blocked. Keep the note once the block clears.
6. When the team cannot clear a block, escalate it once it passes the team's `blocked-dependency-escalation-threshold`. When a plan shows a dependency forecast to miss its need-by date, escalate it then, without waiting for the date.
7. Close the dependency once its delivery has been received and accepted.

How the tools compare:

- **GitHub** links issues as blocked by and blocking, and shows a Blocked icon on project boards and the Issues page. Its project status updates carry a status such as On track or At risk, with start and target dates.
- **Linear** shows a blocking issue with an orange flag and a blocked issue with a red flag, and keeps the relation under Related once the blocker is resolved. Its project updates carry a health of On track, At risk or Off track, mark an overdue update with a dashed outline, and grey out a long-inactive project. Its timeline draws a violated project dependency in red.
- **Jira** flags a blocked work item with its single Impediment value, colours the card yellow, and lets a comment give the reason. Its plans draw a dependency arrow in red when the dependency is off track.
- **Azure Boards** Delivery Plans link work across teams by predecessor and successor, and mark a successor scheduled before its predecessor with red conflict indicators.
- No two of these share a status set, which is why the status vocabulary is a slot.

